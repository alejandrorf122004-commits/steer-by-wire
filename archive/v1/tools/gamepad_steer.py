#!/usr/bin/env python3
"""Control de direccion por GAMEPAD (GameSir via /dev/input/js0).

v2 del steer-by-wire: la entrada es el stick del mando (eje 0 por defecto) en
vez del volante AS5600. Reusa la capa CAN del runtime existente. NO toca el
follow por volante (v1), asi conviven las dos versiones.

Requisitos: can0 ya levantado (p.ej. `sudo ip link set can0 up type can
bitrate 500000 restart-ms 100`). Motor alimentado (24V). Es BANCO.

Uso:
  sudo .venv/bin/python tools/gamepad_steer.py --confirm BANCO_LIBRE
  (opciones: --reverse, --speed-pps, --axis, --deadband, --max-angle-frac)
"""
import argparse
import fcntl
import json
import os
import signal
import struct
import subprocess
import sys
import time
from pathlib import Path

# importar la capa CAN y helpers del runtime (mismo directorio tools/)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steer_by_wire_can_runtime import Uim342Can  # noqa: E402
import steer_by_wire_follow_runtime as rt  # noqa: E402
from sbw_timing import TimingLog  # noqa: E402

JS_DEFAULT = "/dev/input/js0"
LIMITS_FILE = Path(__file__).resolve().parent.parent / ".sbw_motor_limits.json"


def load_limits():
    d = json.loads(LIMITS_FILE.read_text())
    return int(d["center_pulses"]), int(d["left_limit_pulses"]), int(d["right_limit_pulses"])


def open_js(path):
    f = open(path, "rb")
    fl = fcntl.fcntl(f, fcntl.F_GETFL)
    fcntl.fcntl(f, fcntl.F_SETFL, fl | os.O_NONBLOCK)
    return f


def setup_can(iface, bitrate):
    """Levanta can0 con restart-ms 100 (auto-recuperacion de bus-off).
    Corre como root (el script se lanza con sudo). down -> config -> up."""
    subprocess.run(["ip", "link", "set", iface, "down"], check=False)
    subprocess.run(
        ["ip", "link", "set", iface, "type", "can", "bitrate", str(bitrate), "restart-ms", "100"],
        check=True,
    )
    subprocess.run(["ip", "link", "set", iface, "up"], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--js", default=JS_DEFAULT)
    ap.add_argument("--interface", default="can0")
    ap.add_argument("--bitrate", type=int, default=500000)
    ap.add_argument("--no-setup-can", action="store_true", help="no levantar can0 (asumir ya arriba)")
    ap.add_argument("--node-id", type=int, default=13)
    ap.add_argument("--axis", type=int, default=0, help="eje del stick de direccion (0=stick izq X)")
    ap.add_argument("--deadband", type=int, default=3500, help="zona muerta del stick (0..32767)")
    ap.add_argument("--max-angle-frac", type=float, default=1.0, help="fraccion del recorrido a limites (0..1)")
    ap.add_argument("--speed-pps", type=int, default=42667, help="velocidad motor pps (~53.3 pps/RPM; 42667=800RPM, 50667=950RPM)")
    ap.add_argument("--accel-ms", type=int, default=60)
    ap.add_argument("--decel-ms", type=int, default=60)
    ap.add_argument("--command-hz", type=float, default=40.0)
    ap.add_argument("--alpha", type=float, default=0.25, help="suavizado EMA del target del stick")
    ap.add_argument("--command-deadband", type=int, default=200, help="pulsos minimos para reenviar")
    ap.add_argument("--reverse", action="store_true", help="invierte la direccion")
    ap.add_argument("--confirm", default="")
    ap.add_argument("--timing", action="store_true", help="registra tiempos sin consultas CAN adicionales")
    args = ap.parse_args()
    timing = TimingLog(args.timing)

    if args.confirm != "BANCO_LIBRE":
        print("SEGURIDAD: falta --confirm BANCO_LIBRE", flush=True)
        sys.exit(2)

    center, left, right = load_limits()
    frac = max(0.0, min(1.0, args.max_angle_frac))
    span_left = (left - center) * frac
    span_right = (center - right) * frac
    lo, hi = min(left, right), max(left, right)
    print(f"GAMEPAD STEER | center={center} left={left} right={right} | js={args.js} axis={args.axis}", flush=True)

    if not args.no_setup_can:
        try:
            setup_can(args.interface, args.bitrate)
            print(f"can0 configurado (bitrate {args.bitrate}, restart-ms 100).", flush=True)
        except Exception as exc:  # noqa: BLE001
            print(f"AVISO: no pude configurar {args.interface}: {exc}. Continuo (quiza ya esta arriba).", flush=True)

    js = open_js(args.js)
    axis_val = 0

    stop = {"flag": False}

    def on_sig(*_a):
        stop["flag"] = True
    signal.signal(signal.SIGINT, on_sig)
    signal.signal(signal.SIGTERM, on_sig)

    enabled_here = False
    orig_ac = orig_dc = None
    try:
        with Uim342Can(args.interface, args.node_id) as motor:
            if not motor.get_motor_enabled():
                motor.set_motor_enabled(True)
                enabled_here = True
            orig_ac = rt.get_unsigned_parameter(motor, 0x99, 0x19, "AC")
            orig_dc = rt.get_unsigned_parameter(motor, 0x9A, 0x1A, "DC")
            rt.set_unsigned_parameter(motor, 0x99, 0x19, args.accel_ms, "AC")
            rt.set_unsigned_parameter(motor, 0x9A, 0x1A, args.decel_ms, "DC")

            last_target = motor.get_motion_status().absolute_position
            smoothed = float(last_target)
            period = 1.0 / args.command_hz
            next_cmd = time.monotonic()
            next_rep = time.monotonic()
            print("ACTIVO. Mové el stick (eje %d) para dirigir. Ctrl-C para salir." % args.axis, flush=True)

            while not stop["flag"]:
                timing.loop()
                # drenar todos los eventos del joystick
                while True:
                    try:
                        d = js.read(8)
                        if not d:
                            break
                        _tm, val, typ, num = struct.unpack("IhBB", d)
                        if (typ & 0x7F) == 2 and num == args.axis:
                            axis_val = val
                    except BlockingIOError:
                        break

                x = axis_val if abs(axis_val) >= args.deadband else 0
                f = -x / 32767.0  # sentido correcto por defecto (confirmado en banco 30-sep)
                if args.reverse:
                    f = -f
                if f >= 0:
                    target = center + f * span_left
                else:
                    target = center + f * span_right
                target = int(max(lo, min(hi, target)))

                smoothed += args.alpha * (target - smoothed)
                tgt = int(smoothed)

                now = time.monotonic()
                if now >= next_cmd and abs(tgt - last_target) >= args.command_deadband:
                    command_started = time.monotonic()
                    rt.send_tracking_command(motor, tgt, args.speed_pps)
                    timing.record("command", command_started, tgt)
                    last_target = tgt
                    next_cmd = now + period

                if now >= next_rep:
                    status_started = time.monotonic()
                    st = motor.get_motion_status()
                    timing.record("status", status_started)
                    if not rt.motor_status_is_safe(st):
                        print("FALLO motor:", rt.format_status(st), flush=True)
                        break
                    print(
                        f"axis={axis_val:+6d} f={f:+.2f} target={last_target} "
                        f"motor={st.absolute_position} err={last_target - st.absolute_position:+d} "
                        f"speed={st.speed_pps:+d}pps stopped={st.stopped} "
                        f"in_position={st.in_position}" + timing.report(),
                        flush=True,
                    )
                    next_rep = now + 0.2

                time.sleep(0.005)
    finally:
        try:
            with Uim342Can(args.interface, args.node_id) as m:
                m.stop_motion()
                if orig_ac is not None:
                    rt.set_unsigned_parameter(m, 0x99, 0x19, orig_ac, "AC")
                    rt.set_unsigned_parameter(m, 0x9A, 0x1A, orig_dc, "DC")
                if enabled_here:
                    m.set_motor_enabled(False)
        except Exception as exc:  # noqa: BLE001
            print("aviso en cleanup:", exc, flush=True)
        try:
            js.close()
        except Exception:
            pass
        print("GAMEPAD STEER detenido. Si el eje se mueve, corta los 24 V.", flush=True)


if __name__ == "__main__":
    main()
