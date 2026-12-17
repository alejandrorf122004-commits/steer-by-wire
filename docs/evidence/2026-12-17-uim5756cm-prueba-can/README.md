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
## Comparación con el UIM4247CM

Después de confirmar que el UIM4247CM responde en el nodo 5 con la misma Pi, HAT y bitrate, se conectó nuevamente el UIM5756CM y se consultó ese mismo nodo. La alimentación indicada para esta prueba fue 24 V. Solo se enviaron consultas de lectura:

```text
TX 0428008B#
TX 04280091#01
TX 04280091#00
```

No se observó ninguna trama de respuesta durante la captura CAN. La interfaz siguió `ERROR-ACTIVE` a 500 kbit/s. Los contadores acumulados mostraron 140 TX, 6 RX, 0 errores y 0 descartes. Los paquetes RX acumulados pertenecen a actividad previa, no a respuestas de esta captura. No se enviaron órdenes de movimiento ni cambios de parámetros.

## Resultado y alcance

El contraste con el UIM4247CM que sí respondió en el nodo 5 apunta a una diferencia en el conjunto UIM5756CM, su configuración, cableado o condiciones de conexión. La ausencia de respuesta no permite concluir por sí sola que el controlador esté averiado ni que no pueda reportar posición. Tampoco se ha probado si ejecuta órdenes de movimiento.

## Siguiente comprobación

Con la alimentación apagada, revisar en el UIM5756CM el conector y asignación CAN-H/CAN-L, continuidad y referencia común según el manual del motor, terminación del bus y conexión de alimentación al módulo de control. Confirmar también la dirección CAN configurada para ese motor. Después repetir primero `ML` y solo si responde consultar `MS[1]` y `MS[0]`. Mantener el NEMA17 como referencia conocida y no probar movimiento hasta recuperar una comunicación de lectura repetible.
