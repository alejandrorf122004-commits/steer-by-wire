#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gamepad RT dead-man sender for MiliRacing, without cruise/setpoint control."""
import argparse
import os
import select
import signal
import socket
import struct
import sys
import time


EVENT = struct.Struct("IhBB")
running = True


def stop(_signum, _frame):
    global running
    running = False


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--host", required=True, help="IP of the traction Raspberry Pi")
    ap.add_argument("--port", type=int, default=5005)
    ap.add_argument("--js", default="/dev/input/js0")
    ap.add_argument("--axis-rt", type=int, default=4)
    ap.add_argument("--amin", type=int, default=-32767, help="RT released")
    ap.add_argument("--amax", type=int, default=32767, help="RT fully pressed")
    ap.add_argument("--hz", type=float, default=33.0)
    ap.add_argument("--neutral", type=float, default=0.05,
                     help="normalized RT threshold required to arm on release")
    ap.add_argument("--max-seconds", type=float, default=7200)
    args = ap.parse_args()
    if not os.path.exists(args.js):
        sys.exit("No existe %s; conecta el mando antes de iniciar." % args.js)
    if args.amax <= args.amin or args.hz <= 0 or not 0 <= args.neutral < 0.30:
        ap.error("revisa amin/amax, hz y neutral (neutral debe ser < 0.30)")

    signal.signal(signal.SIGINT, stop)
    signal.signal(signal.SIGTERM, stop)
    js = open(args.js, "rb", buffering=0)
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    addr = (args.host, args.port)
    period = 1.0 / args.hz
    span = float(args.amax - args.amin)
    value = 0.0
    got_axis = False
    armed = False
    seq = 0
    started = time.monotonic()
    next_send = started
    next_print = started
    print("RT hombre-muerto -> %s:%d | eje %d | %.0f Hz | consigna 0: P&G; suelta RT para armar. Ctrl-C corta."
          % (args.host, args.port, args.axis_rt, args.hz), flush=True)
    try:
        while running and time.monotonic() - started < args.max_seconds:
            now = time.monotonic()
            wait = max(0.0, min(0.02, next_send - now))
            readable, _, _ = select.select([js], [], [], wait)
            if readable:
                data = js.read(EVENT.size)
                if not data:
                    raise OSError("mando desconectado (fin de /dev/input/js)")
                if len(data) != EVENT.size:
                    continue
                _ms, raw, typ, number = EVENT.unpack(data)
                if (typ & 0x7F) == 2 and number == args.axis_rt:
                    got_axis = True
                    value = max(0.0, min(1.0, (raw - args.amin) / span))
                    if not armed and value <= args.neutral:
                        armed = True
                        print("RT suelto detectado: emisor armado.", flush=True)
            now = time.monotonic()
            if now >= next_send:
                # Never forward a nonzero RT until release was observed after startup.
                output = value if armed and got_axis else 0.0
                seq = (seq + 1) & 0xFFFFFFFF
                sock.sendto(("RT,%d,%.3f" % (seq, output)).encode("ascii"), addr)
                if now >= next_print:
                    bar = "#" * int(output * 20)
                    print("\rRT=%5.1f%% [%-20s] armed=%s" %
                          (output * 100, bar, armed), end="", flush=True)
                    next_print = now + 0.5
                next_send = now + period
    except (OSError, ValueError) as exc:
        print("\nFALLO DE MANDO/RED: %s; envío RT=0 y cierro." % exc, flush=True)
    finally:
        # Best-effort explicit OFF; traction-side 0.30 s watchdog remains the fallback.
        for _ in range(5):
            try:
                seq = (seq + 1) & 0xFFFFFFFF
                sock.sendto(("RT,%d,0.000" % seq).encode("ascii"), addr)
                time.sleep(0.01)
            except OSError:
                break
        js.close()
        sock.close()
        print("\nRT=0 enviado; watchdog del receptor corta si se pierde el enlace.", flush=True)


if __name__ == "__main__":
    main()
