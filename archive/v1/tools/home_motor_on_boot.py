#!/usr/bin/env python3
"""Safely clear latched motion flags and return motor ID 5 to saved center.

This is a one-shot boot homing step. It preserves the UIM342 error history,
clears only the documented MS[0] motion-status flags, and refuses to move if
the driver still reports a fault, is locked, or starts too far outside the
saved steering travel. A fault that reappears during motion causes STOP and
driver disable; it is never ignored or retried in a loop.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

from steer_by_wire_can_runtime import (  # noqa: E402
    CanError,
    Uim342Can,
    UimTimeout,
    format_status,
    signed_le,
)

NODE_ID = 5
BITRATE = 500_000
HOME_SPEED_PPS = 4_000
ACCEL_MS = 250
DECEL_MS = 250
POSITION_TOLERANCE = 80
RECOVERY_MARGIN = 1_500
MAX_HOME_PULSES = 160_000
TIMEOUT_MARGIN_S = 20.0


def configure_can() -> None:
    subprocess.run(["ip", "link", "set", "can0", "down"], check=False, capture_output=True)
    subprocess.run(
        ["ip", "link", "set", "can0", "type", "can", "bitrate", str(BITRATE), "restart-ms", "100"],
        check=True,
        capture_output=True,
        text=True,
    )
    subprocess.run(["ip", "link", "set", "can0", "up"], check=True, capture_output=True, text=True)


def get_saved_limits() -> tuple[int, int, int]:
    path = ROOT / ".sbw_motor_limits.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if int(data.get("motor_id", -1)) != NODE_ID:
        raise CanError(f"El archivo de límites no corresponde al motor ID {NODE_ID}.")
    center = int(data["center_pulses"])
    left = int(data["left_limit_pulses"])
    right = int(data["right_limit_pulses"])
    if not left < center < right:
        raise CanError(f"Centro/límites inconsistentes: {left} < {center} < {right}.")
    return center, left, right


def read_error_history(bus: Uim342Can) -> bytes:
    # ER[0] is read-only here. Do not erase the diagnostic history at startup.
    return bus.get_indexed(0x8F, 0x0F, 0)


def clear_latched_motion_flags(bus: Uim342Can) -> None:
    # Manual UIM342 §6.25: MS[0]=0 clears motion-status flags, not the ER log.
    reply = bus.request(0x91, b"\x00\x00", [0x11])
    if len(reply.data) != 8 or reply.data[0] != 0:
        raise CanError(f"ACK inesperado al limpiar MS[0]: {reply.data.hex(' ')}")


def set_parameter(bus: Uim342Can, control_word: int, value: int, reply_index: int | None = None) -> None:
    data = int(value).to_bytes(4, "little", signed=True)
    expected_cw = 0x2E if reply_index is not None else control_word
    reply = bus.request(control_word | 0x80, data, [expected_cw])
    if reply_index is not None:
        if len(reply.data) != 5 or reply.data[0] != reply_index or signed_le(reply.data[1:]) != value:
            raise CanError(f"ACK inesperado para CW 0x{control_word:02X}: {reply.data.hex(' ')}")


def set_absolute_position(bus: Uim342Can, target: int) -> None:
    data = int(target).to_bytes(4, "little", signed=True)
    # PA SET is acknowledged as DV[4] (CW 0x2E, sub-index 4).
    reply = bus.request(0xA0, data, [0x2E])
    if len(reply.data) != 5 or reply.data[0] != 4 or signed_le(reply.data[1:]) != target:
        raise CanError(f"ACK PA inesperado: {reply.data.hex(' ')}")


def home() -> None:
    if __import__("os").geteuid() != 0:
        raise CanError("Este servicio debe ejecutarse como root para configurar CAN.")
    center, left, right = get_saved_limits()
    configure_can()

    with Uim342Can("can0", NODE_ID, timeout_s=0.5) as bus:
        status = bus.get_motion_status()
        history = read_error_history(bus)
        print(f"Estado al arrancar: {format_status(status)}", flush=True)
        print(f"ER[0] histórico (preservado): {history.hex(' ')}", flush=True)
        print(f"Destino centro={center}; límites={left}..{right}", flush=True)

        if status.locked:
            raise CanError("El driver está bloqueado; no se borrará el bloqueo ni se moverá.")
        if not status.stopped or status.speed_pps != 0:
            bus.stop_motion()
            time.sleep(0.15)
            status = bus.get_motion_status()
            if not status.stopped or status.speed_pps != 0:
                raise CanError(f"El motor no confirmó parada: {format_status(status)}")

        if status.stall or status.error:
            clear_latched_motion_flags(bus)
            time.sleep(0.1)
            status = bus.get_motion_status()
            print(f"Después de limpiar MS[0]: {format_status(status)}", flush=True)
            if status.stall or status.locked or status.error:
                raise CanError("La alarma sigue activa tras limpiar MS[0]; se cancela el auto-centro.")

        current = status.absolute_position
        if current < left - RECOVERY_MARGIN or current > right + RECOVERY_MARGIN:
            raise CanError(
                f"Posición {current} demasiado fuera del recorrido {left}..{right}; no se moverá automáticamente."
            )
        if not left <= center <= right:
            raise CanError("El centro guardado está fuera de los límites.")

        delta = center - current
        if abs(delta) > MAX_HOME_PULSES:
            raise CanError(f"Recorrido de auto-centro demasiado grande: {delta} pulsos.")
        if abs(delta) <= POSITION_TOLERANCE:
            print("Ya está en el centro guardado; no se requiere movimiento.", flush=True)
            if bus.get_motor_enabled():
                bus.set_motor_enabled(False)
            return

        movement_started = False
        last = status
        try:
            if not bus.get_motor_enabled():
                bus.set_motor_enabled(True)
            set_parameter(bus, 0x19, ACCEL_MS)
            set_parameter(bus, 0x1A, DECEL_MS)
            set_absolute_position(bus, center)
            set_parameter(bus, 0x1E, HOME_SPEED_PPS, reply_index=2)
            bus.begin_motion()
            movement_started = True
            deadline = time.monotonic() + abs(delta) / HOME_SPEED_PPS * 2.5 + TIMEOUT_MARGIN_S
            while time.monotonic() < deadline:
                time.sleep(0.1)
                last = bus.get_motion_status()
                print(f"Auto-centro: {format_status(last)}", flush=True)
                if last.stall or last.locked or last.error:
                    raise CanError("La alarma reapareció durante el movimiento; se enviará STOP.")
                if last.stopped and abs(last.absolute_position - center) <= POSITION_TOLERANCE:
                    print(f"Centro alcanzado: {last.absolute_position} pulsos.", flush=True)
                    return
            raise CanError(f"Timeout de auto-centro: {format_status(last)}")
        except UimTimeout as exc:
            if movement_started:
                raise CanError("Se perdió CAN durante el movimiento; no se reintentará el auto-centro.") from exc
            raise
        finally:
            try:
                bus.stop_motion()
            except CanError:
                pass
            try:
                bus.set_motor_enabled(False)
            except CanError:
                pass


if __name__ == "__main__":
    try:
        home()
    except UimTimeout as exc:
        # No-ACK before movement may mean the motor supply or CAN HAT is not ready.
        print(f"AUTO-CENTRO esperando CAN/UIM342: {exc}", file=sys.stderr, flush=True)
        sys.exit(1)
    except subprocess.CalledProcessError as exc:
        print(f"AUTO-CENTRO esperando interfaz CAN: {exc}", file=sys.stderr, flush=True)
        sys.exit(1)
    except Exception as exc:  # startup must fail closed
        print(f"AUTO-CENTRO ABORTADO: {exc}", file=sys.stderr, flush=True)
        sys.exit(2)
