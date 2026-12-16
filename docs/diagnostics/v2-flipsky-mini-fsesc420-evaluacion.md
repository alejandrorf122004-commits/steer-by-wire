# Flipsky Mini FSESC4.20 50A: evaluación para feedback v2

Consulta: 2026-12-13. Estado: candidato experimental, sin compra, sin selección de motor y sin pruebas propias. No confundir modelo simple con Smart, Dual o Plus.

## Resultado

Existe evidencia de uso de Flipsky 4.20 para force feedback mediante CAN, pero ciertos montajes requirieron modificar hardware y calibración de corriente/encoder. No se ha demostrado funcionamiento equivalente de la revisión actualmente vendida sin cambios. No es un reemplazo documentado para el stepper UIM4247CM; evaluar con motor trifásico BLDC/PMSM.

## Evidencias

| Tema | Hallazgo y límite | Fuente |
|---|---|---|
| Precio y especificación | Página consultada: USD56 antes de gastos; 8–60V, corriente anunciada 50A continua/150A pico. No usar esos valores como límites validados en nuestro banco | S1 |
| CAN físico | Video oficial muestra conexión CAN entre dos Mini FSESC4.20; evidencia histórica del modelo, verificar pinout y revisión al comprar | S2 |
| Consigna de corriente por CAN | Código upstream VESC procesa CAN_PACKET_SET_CURRENT y actualiza lazo de corriente; llama timeout_reset. Hay orden de frenado separada: no confundir signo de torque y frenado | S3 |
| Force feedback | Guía de un fork de OpenFFBoard registra pruebas con Flipsky 4.12/4.20 y motor MiGE por CAN | S4 |
| Encoder | Guía S4 conecta ABZ a entradas Hall y reporta modificaciones de filtros; foro independiente AS5047 confirma ese problema para Mini 4.20 de aquella generación | S4,S5 |
| Baja velocidad | Antecedentes modifican shunts para mejorar resolución de corriente y reducir vibración. No prueba que sea necesario siempre ni que aplique igual a revisión actual | S4,S6 |
| Software actual | Wiki principal OpenFFBoard lista VESC por CAN, servo trifásico y ABZ. No confundir compatibilidad de familia con firmware/placa concretos | S7 |
| Timeout | Upstream posee timeout configurable con corriente de frenado; configuración debe comprobarse. No es STO independiente ni garantía de motor libre en todos los fallos | S8 |

## Integración propuesta para estudiar

Pi -> CAN -> VESC en FOC sensorizado -> motor BLDC/PMSM. Encoder del rotor -> VESC para conmutación. AMT212F-V -> RS-485 -> Pi para medición principal del volante.

El AMT212F-V no ofrece ABZ: su RS-485 no se conecta directamente a las entradas Hall/ABI de esta propuesta. No se verificó soporte directo AMT21 en este FSESC; no añadir una conversión a través de la Pi al lazo eléctrico sin analizar latencia. Encoder del rotor y sensor del volante cumplen responsabilidades distintas.

Para simulador falta puente HID force feedback; el ESC solo no se presenta al PC como volante de juegos. OpenFFBoard es antecedente válido, no componente decidido. Si se comparte CAN con UIM, verificar bitrate, identificación completa y posibles colisiones: protocolos de aplicación distintos.

Sensorless no es la base propuesta para esfuerzo suave estático. Requerir sensorización y calibración de ángulo eléctrico. Torque aproximado T=Kt*Iq depende de convenciones, calibración, pérdidas y saturación; corriente del bus no es Iq.

## Modificaciones históricas: no instrucciones para intervenir

La guía de 2021 S4 describe filtros de entradas Hall/ABZ y sustitución de shunts de 1 a 5 mOhm, junto con firmware/escalado correspondiente. La tesis S6 (página impresa y PDF 99, figura 104, inspeccionada visualmente) documenta un montaje similar en 2024, con firmware especial y límite propio de corriente. No copiar límites ni firmware antiguos al hardware actual. Cambiar shunts sin recalibrar medición/protecciones puede producir órdenes erróneas.

## Antes de recomendar compra

Confirmar con proveedor revisión y esquema/pinout, soporte ABZ/AS5047 sin modificaciones, nivel lógico, firmware y hardware target exactos; preguntar por ruido de corriente a bajo esfuerzo. Verificar comportamiento a cero y al invertir esfuerzo con motor elegido. Dimensionar fuente que gestione regeneración o circuito específico; no asumir brake chopper o resistencia integrada por semejanza con ODrive. Calcular costo completo: motor, encoder, cables, fuente, adaptación y posibles modificaciones.

Comparar precisión/repetibilidad y fuerza residual con torque bajo y alto, temperatura y fallos. La capacidad anunciada de alta corriente no garantiza calidad háptica. No comprar por USD56 solamente; mantener como opción económica con mayor trabajo de integración.

## Fuentes

- S1 [Producto exacto Flipsky](https://flipsky.net/collections/electronic-products/products/mini-fsesc4-20-50a-base-on-vesc%C2%AE-4-12-with-aluminum-anodized-heat-sink).
- S2 [Demostración CAN del fabricante, 2020](https://www.youtube.com/watch?v=XeAgao8E6WA). Se consultó descripción indexada; no se analizó el video.
- S3 [VESC comm_can.c upstream](https://github.com/vedderb/bldc/blob/master/comm/comm_can.c), bloque CAN_PACKET_SET_CURRENT. Master es mutable y no certifica lo instalado por Flipsky.
- S4 [Guía de Vincent Manoukian, fork OpenFFBoard, 2021](https://github.com/manoukianv/OpenFFBoard/wiki/Vesc-interface-manual).
- S5 [Experiencia AS5047 con Mini FSESC4.20, 2020](https://vesc-project.com/node/2598).
- S6 [Tesis de simulador, Brno 2024, p.99](https://dspace.vut.cz/server/api/core/bitstreams/ca6c0d40-3658-4388-a86a-ec6cc6d4e7bb/content). PDF descargado temporalmente para lectura, sin redistribuirlo en repositorio.
- S7 [Wiki principal OpenFFBoard, tabla de drivers](https://github.com/Ultrawipf/OpenFFBoard/wiki).
- S8 [VESC timeout.c upstream](https://github.com/vedderb/bldc/blob/master/timeout.c).
