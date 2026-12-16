#!/usr/bin/env python3
"""Control AS5600 con retencion de target para evitar microcomandos al UIM342.

Diferencia contra as5600_steer.py:
- Lee AS5600 rapido.
- Calcula target deseado.
- Solo manda un nuevo target si el cambio es grande Y el motor ya esta cerca,
  o si el nuevo target ayuda a volver/corregir mejor que el target anterior.
- Reenvia el mismo target si el motor queda parado lejos.

Objetivo: que el driver mantenga un movimiento PTP completo en vez de recibir
muchos objetivos pequenos que reinician la rampa y se sienten como trabas.
"""
from __future__ import annotations

import argparse
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steer_by_wire_can_runtime import Uim342Can, build_instruction_id, pack_can_frame  # noqa: E402
import steer_by_wire_follow_runtime as rt  # noqa: E402
from sbw_timing import TimingLog  # noqa: E402

try:
    from smbus2 import SMBus
except Exception:  # noqa: BLE001
    from smbus import SMBus  # type: ignore

AS5600_ADDR = 0x36
AS5600_RAW_ANGLE_REG = 0x0C
AS5600_STATUS_REG = 0x0B
AS5600_COUNTS = 4096
ROOT = Path(__file__).resolve().parent.parent
LIMITS_FILE = ROOT / ".sbw_motor_limits.json"
ZERO_FILE = ROOT / ".sbw_sensor_zero.json"


def load_limits() -> tuple[int, int, int]:
    data = json.loads(LIMITS_FILE.read_text())
    return int(data["center_pulses"]), int(data["left_limit_pulses"]), int(data["right_limit_pulses"])


def load_zero() -> float:
    try:
        return float(json.loads(ZERO_FILE.read_text())["zero_offset_deg"])
    except Exception:  # noqa: BLE001
        return 0.0


def normalize180(angle: float) -> float:
    return (angle + 180.0) % 360.0 - 180.0


def read_raw_angle(bus: SMBus) -> int:
    hi, lo = bus.read_i2c_block_data(AS5600_ADDR, AS5600_RAW_ANGLE_REG, 2)
    return ((hi << 8) | lo) & 0x0FFF


def setup_can(iface: str, bitrate: int) -> None:
    subprocess.run(["ip", "link", "set", iface, "down"], check=False)
    subprocess.run(["ip", "link", "set", iface, "type", "can", "bitrate", str(bitrate), "restart-ms", "100"], check=True)
    subprocess.run(["ip", "link", "set", iface, "up"], check=True)


def send_target(motor: Uim342Can, target: int, speed_pps: int, retries: int = 1) -> None:
    """Confirm PA/SP for every target, then activate with no-ACK BG."""
    for attempt in range(retries + 1):
        stage = "PA"
        try:
            rt.set_absolute_position(motor, target)
            stage = "SP"
            motor.set_ptp_speed(speed_pps)
            motor.sock.send(pack_can_frame(build_instruction_id(motor.node_id, 0x16), b""))
            return
        except rt.UimTimeout:
            if attempt >= retries:
                raise
            print(f"CAN_RETRY stage={stage} target={target} attempt={attempt + 1}", flush=True)
            time.sleep(0.005)


def target_from_angle(angle_rel: float, args: argparse.Namespace, center: int, left: int, right: int) -> tuple[int, float]:
    if abs(angle_rel) < args.deadband_deg:
        angle_rel = 0.0
    f = -angle_rel / args.max_angle_deg
    if args.reverse:
        f = -f
    f = max(-1.0, min(1.0, f))
    if f >= 0.0:
        target = center + f * (left - center)
    else:
        target = center + f * (center - right)
    lower, upper = min(left, right), max(left, right)
    return int(max(lower, min(upper, round(target)))), f


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--i2c-bus", type=int, default=1)
    ap.add_argument("--interface", default="can0")
    ap.add_argument("--bitrate", type=int, default=500000)
    ap.add_argument("--no-setup-can", action="store_true")
    ap.add_argument("--node-id", type=int, default=13)
    ap.add_argument("--can-timeout-s", type=float, default=0.35, help="Espera de ACK CAN; valor mayor aumenta la latencia en reintentos.")
    ap.add_argument("--zero-deg", type=float, default=None)
    ap.add_argument("--max-angle-deg", type=float, default=90.0)
    ap.add_argument("--deadband-deg", type=float, default=1.0)
    ap.add_argument("--speed-pps", type=int, default=60000)
    ap.add_argument("--accel-ms", type=int, default=80)
    ap.add_argument("--decel-ms", type=int, default=80)
    ap.add_argument("--sensor-hz", type=float, default=100.0)
    ap.add_argument("--status-hz", type=float, default=5.0)
    ap.add_argument("--command-hz", type=float, default=40.0, help="Frecuencia de envio de objetivos al motor.")
    ap.add_argument("--target-alpha", type=float, default=0.25, help="Suavizado del objetivo, como en gamepad_steer.")
    ap.add_argument("--angle-alpha", type=float, default=0.45, help="Filtro del angulo; mayor = mas rapido.")
    ap.add_argument("--command-deadband", type=int, default=160)
    ap.add_argument("--reverse", action="store_true")
    ap.add_argument("--confirm", default="")
    ap.add_argument("--timing", action="store_true", help="registra tiempos sin consultas CAN adicionales")
    args = ap.parse_args()
    timing = TimingLog(args.timing)

    if args.confirm != "BANCO_LIBRE":
        print("SEGURIDAD: falta --confirm BANCO_LIBRE", flush=True)
        sys.exit(2)
    if not 0.01 <= args.can_timeout_s <= 0.35:
        raise SystemExit("can-timeout-s debe estar entre 0.01 y 0.35 segundos")
    if not 0.0 < args.angle_alpha <= 1.0:
        raise SystemExit("angle-alpha debe estar entre 0 y 1")
    if not (0 < args.command_hz <= 50 and 0 < args.status_hz <= 50 and args.sensor_hz > 0):
        raise SystemExit("Frecuencias invalidas: command/status entre 0 y 50 Hz; sensor mayor que 0")
    if not 0.0 < args.target_alpha <= 1.0:
        raise SystemExit("target-alpha debe estar entre 0 y 1")

    center, left, right = load_limits()
    zero = args.zero_deg if args.zero_deg is not None else load_zero()
    print(
        f"AS5600 HOLD | center={center} left={left} right={right} zero={zero:.2f} "
        f"max_angle=+/-{args.max_angle_deg}deg speed={args.speed_pps}pps",
        flush=True,
    )

    bus = SMBus(args.i2c_bus)
    st = bus.read_byte_data(AS5600_ADDR, AS5600_STATUS_REG)
    if not (st & 0x20):
        print("AVISO: AS5600 no detecta iman (MD=0).", flush=True)

    if not args.no_setup_can:
        setup_can(args.interface, args.bitrate)
        print(f"can0 configurado bitrate={args.bitrate}", flush=True)

    stop = {"flag": False}

    def on_sig(*_a):
        stop["flag"] = True

    signal.signal(signal.SIGINT, on_sig)
    signal.signal(signal.SIGTERM, on_sig)

    enabled_here = False
    orig_ac = orig_dc = None
    filtered_angle: float | None = None
    smoothed_target: float | None = None
    last_sensor_angle = 0.0
    last_f = 0.0

    try:
        with Uim342Can(args.interface, args.node_id, timeout_s=args.can_timeout_s) as motor:
            if not motor.get_motor_enabled():
                motor.set_motor_enabled(True)
                enabled_here = True
            orig_ac = rt.get_unsigned_parameter(motor, 0x99, 0x19, "AC")
            orig_dc = rt.get_unsigned_parameter(motor, 0x9A, 0x1A, "DC")
            rt.set_unsigned_parameter(motor, 0x99, 0x19, args.accel_ms, "AC")
            rt.set_unsigned_parameter(motor, 0x9A, 0x1A, args.decel_ms, "DC")
            motor.set_ptp_speed(args.speed_pps)

            status = motor.get_motion_status()
            commanded_target = status.absolute_position
            desired_target = commanded_target
            smoothed_target = float(commanded_target)
            last_sent_target = commanded_target
            last_sent_at = time.monotonic()
            last_progress_at = last_sent_at
            last_progress_position = status.absolute_position
            recovery_attempts = 0
            sensor_period = 1.0 / args.sensor_hz
            status_period = 1.0 / args.status_hz
            command_period = 1.0 / args.command_hz
            next_sensor = time.monotonic()
            next_status = time.monotonic()
            next_command = time.monotonic()

            print("ACTIVO HOLD. Mueve el volante; Ctrl-C para salir.", flush=True)
            while not stop["flag"]:
                timing.loop()
                now = time.monotonic()
                if now >= next_sensor:
                    try:
                        sensor_started = time.monotonic()
                        raw = read_raw_angle(bus)
                        timing.record("i2c", sensor_started)
                        angle = normalize180(raw * 360.0 / AS5600_COUNTS - zero)
                        if filtered_angle is None:
                            filtered_angle = angle
                        else:
                            delta = normalize180(angle - filtered_angle)
                            filtered_angle = normalize180(filtered_angle + args.angle_alpha * delta)
                        last_sensor_angle = filtered_angle
                        desired_target, last_f = target_from_angle(filtered_angle, args, center, left, right)
                        smoothed_target += args.target_alpha * (desired_target - smoothed_target)
                    except OSError as exc:
                        print(f"I2C_ERROR {exc}", flush=True)
                    next_sensor = now + sensor_period

                if now >= next_command:
                    next_target = int(smoothed_target)
                    if abs(next_target - last_sent_target) >= args.command_deadband:
                        command_started = time.monotonic()
                        send_target(motor, next_target, args.speed_pps)
                        timing.record("command", command_started, next_target)
                        commanded_target = next_target
                        last_sent_target = next_target
                        last_sent_at = time.monotonic()
                    next_command = now + command_period

                if now >= next_status:
                    status_started = time.monotonic()
                    status = motor.get_motion_status()
                    timing.record("status", status_started)
                    if not rt.motor_status_is_safe(status):
                        print("FALLO motor:", rt.format_status(status), flush=True)
                        break
                    checked_at = time.monotonic()
                    position_error = commanded_target - status.absolute_position
                    if abs(status.absolute_position - last_progress_position) >= 8:
                        last_progress_position = status.absolute_position
                        last_progress_at = checked_at
                        recovery_attempts = 0
                    if abs(position_error) <= args.command_deadband:
                        last_progress_at = checked_at
                        recovery_attempts = 0
                    elif checked_at - last_progress_at >= 1.0:
                        raise rt.TrackingError("Motor sin progreso durante 1 s lejos del objetivo")
                    elif status.stopped and status.speed_pps == 0 and checked_at - last_sent_at >= 0.2:
                        if recovery_attempts >= 3:
                            raise rt.TrackingError("Motor detenido lejos del objetivo tras 3 recuperaciones")
                        recovery_started = time.monotonic()
                        send_target(motor, commanded_target, args.speed_pps)
                        timing.record("command", recovery_started, commanded_target)
                        last_sent_at = time.monotonic()
                        recovery_attempts += 1
                        print(f"CAN_RECOVER target={commanded_target} attempt={recovery_attempts}", flush=True)
                    print(
                        f"wheel={last_sensor_angle:+7.2f}deg f={last_f:+.2f} desired={desired_target} "
                        f"cmd={commanded_target} motor={status.absolute_position} "
                        f"err={commanded_target - status.absolute_position:+d} "
                        f"speed={status.speed_pps:+d}pps stopped={status.stopped} "
                        f"in_position={status.in_position}" + timing.report(),
                        flush=True,
                    )
                    next_status = now + status_period

                time.sleep(0.002)
    finally:
        try:
            with Uim342Can(args.interface, args.node_id, timeout_s=args.can_timeout_s) as m:
                m.stop_motion()
                if orig_ac is not None:
                    rt.set_unsigned_parameter(m, 0x99, 0x19, orig_ac, "AC")
                    rt.set_unsigned_parameter(m, 0x9A, 0x1A, orig_dc, "DC")
                if enabled_here:
                    m.set_motor_enabled(False)
        except Exception as exc:  # noqa: BLE001
            print("aviso en cleanup:", exc, flush=True)
        try:
            bus.close()
        except Exception:
            pass
        print("AS5600 HOLD detenido. Si el eje se mueve, corta los 24 V.", flush=True)


if __name__ == "__main__":
    main()
