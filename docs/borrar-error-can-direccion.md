# Borrar una alarma CAN de la dirección

Guía limitada al motor de dirección UIM342, nodo CAN **ID 5**. No trata el acelerador.

## Qué significa “borrar el error”

El controlador tiene dos datos distintos:

- `MS[0]`: banderas de estado de movimiento que pueden quedar enclavadas, como `stall` o `error`.
- `ER[0]`: historial de errores del controlador. Es diagnóstico histórico; el procedimiento del proyecto lo lee y lo conserva, no lo borra.

El código de la Raspberry limpia `MS[0]` escribiendo cero, según el manual UIM342 §6.25. Después vuelve a consultar el estado. Si la alarma sigue activa, cancela el proceso. No intenta ocultar ni ignorar una falla persistente.

## Antes de intervenir

1. Inmoviliza el carro; deja las ruedas delanteras libres y el paro de emergencia a mano.
2. Comprueba alimentación y cableado CAN. Borrar una bandera no repara un cable suelto, un driver bloqueado ni una falla eléctrica.
3. No desconectes CAN ni la alimentación mientras el motor esté moviéndose.

## Consultar el estado sin mover

Con el servicio GameSir activo, consulta su registro para leer el estado sin interrumpir el bus:

```bash
journalctl -u miliracing-direccion.service -n 20 --no-pager
```

Reserva las consultas directas de abajo para una sesión de diagnóstico con el servicio de control detenido. El programa de diagnóstico reconfigura `can0` al iniciar.

En la Raspberry de dirección, desde el proyecto:

```bash
cd ~/Documentos/steer-by-wire
sudo .venv/bin/python tools/steer_by_wire_can_runtime.py --node-id 5 status
```

El comando consulta el motor y muestra si está detenido, bloqueado o reporta `stall/error`; no ordena movimiento. Para revisar también la configuración CAN:

```bash
sudo .venv/bin/python tools/steer_by_wire_can_runtime.py --node-id 5 diagnose
```

## Limpieza recuperable incluida en el arranque

El servicio `steer-home-on-boot.service` ejecuta `tools/home_motor_on_boot.py`. Ese programa:

1. Lee el estado del nodo 5 y conserva una lectura de `ER[0]`.
2. Confirma que el motor esté parado; si hace falta, manda `ST` y verifica la parada.
3. Si `stall` o `error` están activos, escribe `MS[0]=0` y vuelve a leer el estado.
4. Si el error persiste, aborta. Si se limpió, continúa con el auto-centro guardado; por tanto, **este servicio puede mover el motor**.

Para inspeccionar el resultado de una ejecución ya realizada:

```bash
sudo systemctl status steer-home-on-boot.service --no-pager
sudo journalctl -u steer-home-on-boot.service -n 80 --no-pager
```

No ejecutes `systemctl restart steer-home-on-boot.service` como si fuera un borrado sin movimiento: al limpiar la bandera, el servicio puede llevar la dirección al centro guardado. Úsalo solo con el banco asegurado y preparado para ese movimiento.

## Si vuelve a aparecer

Si la alarma reaparece inmediatamente o el servicio informa `driver bloqueado`, pérdida de CAN, `ACK` inesperado o error persistente:

1. No repitas el borrado en bucle ni fuerces el motor.
2. Mantén el sistema parado y corta la alimentación del driver si no confirma parada.
3. Revisa cableado y terminación CAN, alimentación, conectores, bloqueo del driver y el código de `ER[0]` en los registros.
4. Después de corregir la causa, vuelve a consultar `status` antes de permitir movimiento.

## Archivos del proyecto

- `tools/home_motor_on_boot.py`: limpieza controlada de `MS[0]`, verificación y auto-centro.
- `systemd/steer-home-on-boot.service`: unidad que ejecuta ese procedimiento al iniciar.
- `tools/steer_by_wire_can_runtime.py`: comandos `status` y `diagnose` de solo lectura.
- `docs/manuals/uim342-notes.md`: notas del manual UIM342.
