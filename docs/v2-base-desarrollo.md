# Steer-by-Wire v2

Actualizado el 15 de diciembre de 2026. El proyecto está en preparación de banco y definición de arquitectura.

## Objetivos de desarrollo

Esta versión busca mejorar la medición del volante, utilizar un actuador de dirección con mayor margen y estudiar feedback activo. También se prevé preparar un modo simulador y perfiles de resistencia suave, normal y deportivo.

El software de esta versión se desarrollará desde cero. La v1 se conserva como registro de resultados y respaldo de configuración. Antes de conectar los motores, se revisarán los servicios de arranque de la Pi.

Hasta aproximadamente febrero de 2027 el trabajo se realizará en banco, por disponibilidad del vehículo. Las pruebas de banco tendrán sus propios criterios de aceptación; la validación en el vehículo queda para una etapa posterior.

## Hardware disponible

| Función | Equipo | Pendiente |
|---|---|---|
| Cómputo | Raspberry Pi Zero 2 W | Raspbian 12; servicios de movimiento de v1 deshabilitados |
| Comunicaciones | RS485 CAN HAT Rev2.1, cristal marcado 12.000 MHz | `can0` a 500 kbit/s; identificar transceptor y aclarar reloj MCP2515 |
| Dirección | UIM5756CM con EG23-G20-D8, 20:1 | Identificar controlador y firmware; medir respuesta |
| Feedback experimental | UIM4247CM con UIM342H02P | Comparar transmisión directa y EG17-G50, 50:1 |
| Medición principal | Same Sky AMT212F-V | Llegó al casillero en Doral; llegada al banco estimada en 3–4 días |
| Alimentación provisional | DVE 12 V/2 A y Bose 12 V/1,8 A en serie | Medir comportamiento y consumo antes de ampliar las pruebas |

Las dos fuentes ya se utilizaron en serie con un motor por vez y sin carga, con funcionamiento satisfactorio. Faltan registros completos de esas pruebas. En v1 se registró como antecedente un consumo máximo aproximado de 1 A con el NEMA17, reductora y carga de dirección. Esa referencia no determina el consumo del NEMA23 ni el de ambos motores juntos.

## Decisiones de arquitectura

La arquitectura separará adquisición de datos, control de dirección, feedback, supervisión, calibración y registro. Por ahora son responsabilidades lógicas; quedan por definir lenguaje, procesos, interfaces y frecuencias.

Cada medición deberá incluir unidad, origen, tiempo y validez. Se registrarán órdenes, posiciones, eventos y configuración para poder reproducir errores y comparar cambios.

El AMT se utilizará como sensor principal del volante. La lectura del encoder del motor debe verificarse antes de considerarlo una segunda medida. La comparación entre sensores podría ayudar a detectar discrepancias. Para interpretarlas, también deben revisarse sus referencias, sincronización y posibles fallos comunes.

El control de torque firmado del UIM sigue sin confirmarse. Antes de definir el feedback, es necesario investigar la lectura del controlador y comprobar qué variables mide y qué órdenes admite. También deben definirse la supervisión independiente y la inhibición de potencia, funciones que la Pi por sí sola no garantiza.

## Volante y autoría

El diseño original «Manubrio 2» pertenece a Laura Daniela, estudiante de Ingeniería Mecatrónica. Queda pendiente confirmar sus apellidos. Los modelos de fabricantes mantienen sus créditos. Los demás desarrollos propios del proyecto corresponden al autor del repositorio, salvo que se indique otra colaboración.

El ancho medido en CAD es de aproximadamente 253,33 mm y el radio preliminar de agarre es 118,94 mm. El recorrido previsto es ±90°. Faltan masa, inercia, materiales y diseño definitivo del montaje.

Los [archivos y su procedencia](../hardware/cad/assemblies/steering-wheel-v2/README.md) están guardados con las [capturas dimensionales](evidence/2026-12-13-volante-v2-dimensiones/README.md).

## Trabajo previsto

Se prevé incorporar registro sincronizado, calibración verificable, perfiles de feedback, medición en la salida real de dirección, supervisión independiente y ensayos con carga y fallos controlados. En etapas posteriores se estudiarán medición de torque, reproducción de registros y conexión a simuladores. Cada incorporación dependerá de los resultados anteriores.

Para cada decisión se registrarán el requisito, las alternativas, el cálculo o fundamento, la prueba y su resultado. La documentación permitirá justificar la arquitectura y sus límites con datos del proyecto.

## Próximo paso

La inspección inicial de la Raspberry Pi se completó el 17 de diciembre. La siguiente actividad es identificar cada controlador mediante lecturas de solo consulta y resolver la configuración CAN. Luego se preparará el banco y se definirán criterios antes de habilitar movimiento. La [hoja de ruta](plan-semanal-v2-2026-12-14.md) contiene la secuencia actualizada.

## Documentación

- [Arquitectura de software](software-architecture-v2.md)
- [Revisión de fichas y pendientes](diagnostics/v2-revision-paquete-documental-2026-12-15.md)
- [Manuales y documentación por componente](manuals/README.md)
- [Índice de evidencias](README.md)

Las fichas específicas indican torque de retención de 0,44 y 1,2 N·m para los motores. Difieren de las páginas de producto consultadas inicialmente. Con las relaciones de reducción y eficiencia ilustrativa del 94 %, la comparación calculada es 20,68 frente a 22,56 N·m, aproximadamente +9,1 %. Esto no demuestra torque dinámico; la reductora EG17 tiene límites de 10 N·m admisibles y 20 momentáneos.

Los reportes para el dashboard se prepararán al solicitar una actualización, en docs/reports/dashboard/, con avances, pendientes, evidencia y fechas. La raíz contiene el trabajo activo de v2 y `archive/v1/` conserva el desarrollo anterior.

La inspección de la Pi se completó el 17 de diciembre. Se identificó Raspbian 12 y se detuvieron/deshabilitaron los tres servicios de v1 que podían enviar comandos de dirección, acelerador o centrado al arrancar. `can0` usa la configuración de 500 kbit/s, con una observación del reloj del controlador que queda por aclarar. Ver [registro de inspección](evidence/2026-12-15-rpi-hat-identificacion/README.md). La siguiente etapa es identificar los controladores de los motores antes de habilitar movimiento.

La primera consulta `ML` al UIM5756CM se realizó el 17 de diciembre a 500 kbit/s. Se consultaron ID 5, 13, 10 y se recorrieron IDs 1–127; no hubo respuestas. No se enviaron órdenes de movimiento. El TX de Pi/HAT registró 130 tramas y el RX cero. El resultado es inconcluso para el controlador porque todavía falta validar CAN con el UIM4247CM conocido. Ver [registro del ensayo](evidence/2026-12-17-uim5756cm-prueba-can/README.md).
