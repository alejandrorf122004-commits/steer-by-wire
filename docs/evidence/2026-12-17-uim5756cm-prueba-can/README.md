# Primera prueba de comunicación con el UIM5756CM

Fecha: 17 de diciembre de 2026. Tipo: lectura CAN, sin movimiento ordenado.

## Preparación y alcance

- Raspberry Pi Zero 2 W con Raspbian GNU/Linux 12.
- Interfaz `can0` activada durante la prueba a 500 kbit/s.
- Los servicios de movimiento de v1 estaban deshabilitados. No se encontraron procesos de dirección activos.
- El motor UIM5756CM estaba conectado a 24 V y al bus CAN, desacoplado y libre, según preparación del banco.
- La Pi/HAT recibió solicitudes de identificación `ML` de solo lectura, según manual UIM342 V6.05 §6.4 y protocolo CAN directo §2.5.
- Se consultaron nodos CAN 5, 13 y 10, y luego los identificadores 1–127. No se enviaron órdenes de movimiento ni cambios de parámetros.

## Resultado observado

`cansend` aceptó 130 tramas de transmisión. `can0` permaneció `ERROR-ACTIVE` a 500 kbit/s. Al terminar, los contadores mostraron 130 TX y 0 RX, 0 errores y 0 descartes. No se recibió respuesta `ML` de ningún nodo.

Resultado: **sin respuesta de aplicación al barrido de identificación**. Esto todavía no permite concluir que el controlador esté averiado. Las causas posibles incluyen dirección/configuración CAN distinta, discrepancia de temporización, HAT o transceptor/cableado, alimentación o falla del controlador. El conteo TX confirma que Linux transmitió tramas; por sí solo no demuestra que el controlador las procesara.

El MCP2515 informó reloj de 6 MHz aunque el cristal está marcado 12.000 MHz y el overlay declara 12 MHz. Esta discrepancia requiere aclaración. No se cambió la configuración persistente.

## Siguiente comprobación

Repetir lectura `ML` con el UIM4247CM conocido como referencia, después de apagar la fuente y cambiar físicamente el dispositivo. Mantener Pi, HAT, cableado y bitrate iguales, y conectar un solo motor por vez. No conectar ni desconectar CAN con el motor energizado. Si el UIM4247CM tampoco responde, revisar primero el lado Pi/HAT, temporización, transceptor, conexiones y terminación. Si responde y el UIM5756CM continúa sin responder, investigar el conjunto del NEMA23 antes de plantear reemplazo del controlador.

Para probar movimiento se requiere primero una comunicación de referencia y un procedimiento de movimiento con límites numéricos, protección mecánica, tensión/corriente observadas y parada local. Esta prueba no incluyó movimiento.
