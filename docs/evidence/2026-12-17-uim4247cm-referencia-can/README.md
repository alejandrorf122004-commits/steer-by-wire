# Referencia CAN del UIM4247CM

Fecha: 17 de diciembre de 2026. Tipo: consultas de lectura, sin orden de movimiento.

## Equipo y condiciones

- Raspberry Pi Zero 2 W con Raspbian GNU/Linux 12.
- HAT RS485 CAN Rev2.1 y `can0` configurada durante el ensayo a 500 kbit/s.
- Motor de feedback UIROBOT UIM4247CM con controlador identificado en su etiqueta como UIM342H02P, variante CM. Conjunto conectado según el montaje de banco del momento. No se ordenó movimiento.
- Las pruebas anteriores confirmaron que los servicios de movimiento heredados de v1 estaban deshabilitados.
- Se consultó primero el nodo 13, tomado del código de v1 como referencia histórica. No se recibió respuesta. La consulta al nodo 5 sí recibió respuesta. El ID 5 se usa como nodo de comunicación observado para este controlador, no como ID universal.

## Identificación

Consulta `ML` con ACK en el nodo 5:

```text
TX 0428008B#
RX 0508000B#22140901C9099B01
```

La respuesta es compatible con un controlador UIM342H02, variante CM. Los bytes de firmware se conservan en bruto (`C9 09` en el campo correspondiente del manual UIM342 V6.05). No se interpreta aquí una versión legible sin validar el formato exacto de codificación.

## Lectura de velocidad y posición

Según UIM342 V6.05 §6.25, `MS[1]` solicita la velocidad actual y posición absoluta, y `MS[0]` solicita banderas de estado y posición relativa. La consulta usa el código de control `0x91` con ACK y un byte índice.

Tres lecturas `MS[1]` consecutivas devolvieron:

```text
TX 04280091#01
RX 05080011#010000007864FFFF
```

Interpretación de campos conforme al manual:

- índice `d0`: `0x01`.
- velocidad `d3:d1`: `0`, consistente con el motor detenido durante la lectura.
- posición absoluta `d7:d4`: `0xFFFF6478`, equivalente a −39 816 si se interpreta como entero con signo de 32 bits.
- las tres lecturas absolutas consecutivas dieron el mismo valor.

Lectura `MS[0]`:

```text
TX 04280091#00
RX 05080011#0038010000000000
```

La posición relativa `d7:d4` es cero. Las banderas observadas se guardan en bruto (`d1=0x38`, `d2=0x01`) para su decodificación posterior según la tabla de estado del manual y la configuración física de entradas.

Contadores al terminar: 137 tramas TX, 6 paquetes RX acumulados en la interfaz desde que se habilitó, 0 errores y 0 paquetes descartados. El bus permaneció en estado `ERROR-ACTIVE` a 500 kbit/s.

## Conclusión y límites

La Pi, HAT, interfaz CAN y controlador UIM4247CM intercambian consultas con ACK en el nodo 5. Esto verifica la ruta de lectura para esta configuración y proporciona una referencia antes de volver a consultar el NEMA23.

La lectura absoluta −39 816 es una cuenta reportada por el controlador. No es todavía un ángulo calibrado del volante. Para convertirla a grados se debe verificar la escala efectiva del encoder, la relación mecánica, el sentido y un cero físico de referencia. La posición relativa cero indica que el contador relativo reportado estaba en cero al momento de la consulta, no que el eje estuviera necesariamente en un cero mecánico.

No se probaron movimiento, respuesta dinámica, precisión angular, parada, deshabilitación ni pérdida de comunicación. La identificación por CAN y su interpretación se basan en el manual UIM342 V6.05 guardado en `docs/manuals/UIM342_V6.05.pdf`.

## Siguiente paso

Con la fuente apagada, cambiar el UIM4247CM por el UIM5756CM y repetir primero `ML` en el nodo 5, manteniendo el mismo HAT, cableado y bitrate. Si responde, consultar `MS[1]` y `MS[0]` sin ordenar movimiento. Esta comparación determinará si el NEMA23 también responde por CAN antes de diseñar una prueba de movimiento.
