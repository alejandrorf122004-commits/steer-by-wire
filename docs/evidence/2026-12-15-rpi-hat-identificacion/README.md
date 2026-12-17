# Raspberry Pi y HAT de comunicaciones

Registro del 15 de diciembre de 2026.

Se conserva la Raspberry Pi Zero 2 W utilizada en v1. La fotografía recibida muestra el HAT, no la Pi.

La serigrafía visible identifica RS485 CAN HAT Rev2.1, bornes CAN H/L y RS485 B/A, y selectores de terminación 120R. No se fija posición eléctrica de los selectores ni frecuencia del cristal a partir de esta foto. El repositorio lo identifica previamente como Waveshare WVS-14882; la foto no muestra referencia comercial ni marca suficientes para confirmar por sí sola ese código.

Se conserva fotografía original sin modificar en 01-rs485-can-hat-rev2-1.jpg.

Pendientes de inspección: marcado legible del cristal y circuitos, posición de terminaciones, pinout específico de revisión, conexión RS-485, configuración efectiva de la Pi y estado de servicios. La configuración histórica de oscilador debe contrastarse con la placa; no aplicar ejemplos genéricos de 8 MHz sin verificar.

El hardware se conserva y el software v2 comienza desde cero, según decisión del proyecto.

## Revisión de arranque y CAN, 17 de diciembre de 2026

Acceso por SSH a `cnvte11@192.168.2.32`. Sistema identificado como Raspbian GNU/Linux 12 (Bookworm), kernel `6.6.51+rpt-rpi-v7`, arquitectura ARM de 32 bits.

Al iniciar la revisión estaban habilitados y ejecutándose `miliracing-direccion.service` y `miliracing-rt-gamesir.service`. El primero preparaba `can0` a 500 kbit/s y lanzaba `gamepad_steer.py` para el nodo 5. El segundo ejecutaba el emisor de acelerador por UDP. `steer-home-on-boot.service` también estaba habilitado e intentó actuar al arrancar, pero falló porque la red CAN estaba caída. No había motores conectados.

Se detuvieron y deshabilitaron esos tres servicios con `systemctl disable --now`. Se comprobó que los cinco servicios relacionados consultados (`miliracing-direccion`, `miliracing-rt-gamesir`, `steer-home-on-boot`, `steer-gamesir`, `direccion-as5600`) quedan deshabilitados e inactivos. No aparecieron procesos de dirección/motor en la revisión final. `direccion-as5600` y `steer-gamesir` ya estaban deshabilitados. La configuración de la v1 se conserva, pero no arrancará automáticamente desde esas unidades.

La interfaz `can0` quedó activa a 500 kbit/s durante la inspección. En `/boot/firmware/config.txt` aparecen SPI habilitado y `dtoverlay=mcp2515-can0,oscillator=12000000,interrupt=25,spimaxfrequency=10000000`. El controlador informó `clock 6000000` en la salida de `ip -details link`, dato que debe aclararse antes de validar temporización CAN. No se transmitieron órdenes de movimiento ni se modificó el overlay.

Esta inspección no cubrió de forma exhaustiva todos los mecanismos posibles de arranque del sistema. Antes de ensayar se revisarán la configuración del driver UIM, conexión CAN y parada local.
