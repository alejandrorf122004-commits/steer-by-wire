# Steer-by-Wire v2

Actualizado el 15 de diciembre de 2026. El proyecto está en preparación de banco y definición de arquitectura.

## Qué quiero desarrollar

En esta versión quiero mejorar la medición del volante, utilizar un actuador de dirección con mayor margen y estudiar feedback activo. También quiero preparar un modo simulador y perfiles de resistencia suave, normal y deportivo.

Voy a desarrollar el software desde cero. Conservo la v1 como registro de resultados y para recuperar la configuración anterior si hace falta. Antes de conectar los motores revisaré los servicios de arranque de la Pi.

Hasta aproximadamente febrero de 2027 trabajaré en banco porque no tengo acceso al carro. Las pruebas de banco tendrán sus propios criterios de aceptación; la validación en el vehículo queda para una etapa posterior.

## Hardware disponible

| Función | Equipo | Pendiente |
|---|---|---|
| Cómputo | Raspberry Pi Zero 2 W | Revisar sistema, acceso y servicios |
| Comunicaciones | RS485 CAN HAT Rev2.1, cristal marcado 12.000 MHz | Identificar transceptor y verificar configuración |
| Dirección | UIM5756CM con EG23-G20-D8, 20:1 | Identificar controlador y firmware; medir respuesta |
| Feedback experimental | UIM4247CM con UIM342H02P | Comparar transmisión directa y EG17-G50, 50:1 |
| Medición principal | Same Sky AMT212F-V | Llegó al casillero en Doral; espero tenerlo en banco en 3–4 días |
| Alimentación provisional | DVE 12 V/2 A y Bose 12 V/1,8 A en serie | Medir comportamiento y consumo antes de ampliar las pruebas |

Ya utilicé las dos fuentes en serie con un motor por vez y sin carga. Funcionaron bien en esas pruebas, aunque no guardé mediciones completas. En v1 observé aproximadamente 1 A como máximo con el NEMA17, reductora y carga de dirección. Esa referencia no determina el consumo del NEMA23 ni el de ambos motores juntos.

## Decisiones de arquitectura

Separaré adquisición de datos, control de dirección, feedback, supervisión, calibración y registro. Por ahora son responsabilidades lógicas; todavía tengo que decidir lenguaje, procesos, interfaces y frecuencias.

Cada medición deberá incluir unidad, origen, tiempo y validez. Quiero registrar órdenes, posiciones, eventos y configuración para poder reproducir errores y comparar cambios.

El AMT será el sensor principal del volante. Investigaré la lectura del encoder del motor como segunda medida. El desacuerdo entre sensores puede ayudar a detectar un fallo, pero tendré que estudiar también sus referencias y fallos comunes.

El control de torque firmado del UIM sigue sin confirmar. Antes de decidir cómo generar feedback necesito comprobar qué mide y qué permite ordenar el controlador. La Pi tampoco resuelve por sí sola la supervisión independiente y la inhibición de potencia.

## Volante y autoría

El diseño original «Manubrio 2» es de mi compañera Laura Daniela, estudiante de Ingeniería Mecatrónica. Tengo pendiente confirmar sus apellidos. Los modelos de fabricantes mantienen sus créditos. Los demás desarrollos propios del proyecto son míos salvo que indique otra colaboración.

El ancho medido en CAD es aproximadamente 253,33 mm y el radio preliminar de agarre es 118,94 mm. El recorrido previsto es ±90°. Faltan masa, inercia, materiales y diseño definitivo del montaje.

Los [archivos y su procedencia](../hardware/cad/assemblies/steering-wheel-v2/README.md) están guardados con las [capturas dimensionales](evidence/2026-12-13-volante-v2-dimensiones/README.md).

## Trabajo previsto

Quiero incorporar registro sincronizado, calibración verificable, perfiles de feedback, medición en la salida real de dirección, supervisión independiente y ensayos con carga y fallos controlados. Más adelante estudiaré medición de torque, reproducción de registros y conexión a simuladores. Cada incorporación dependerá de los resultados anteriores.

Para cada decisión registraré el requisito, las alternativas, el cálculo o fundamento, la prueba y su resultado. Quiero poder explicar tanto la arquitectura como sus límites con datos del proyecto.

## Próximo paso

El miércoles 16 revisaré la Raspberry Pi con la potencia de los motores desconectada. Después identificaré cada controlador por separado y prepararé los primeros ensayos limitados. La [hoja de ruta](plan-semanal-v2-2026-12-14.md) contiene la secuencia propuesta.

## Documentación

- [Arquitectura de software](software-architecture-v2.md)
- [Revisión de fichas y pendientes](diagnostics/v2-revision-paquete-documental-2026-12-15.md)
- [Manuales y documentación por componente](manuals/README.md)
- [Índice de evidencias](README.md)

Las fichas específicas indican torque de retención de 0,44 y 1,2 N·m para los motores. Difieren de las páginas de producto consultadas inicialmente. Con las relaciones de reducción y eficiencia ilustrativa del 94 %, la comparación calculada es 20,68 frente a 22,56 N·m, aproximadamente +9,1 %. Esto no demuestra torque dinámico; la reductora EG17 tiene límites de 10 N·m admisibles y 20 momentáneos.

Los reportes para el dashboard se prepararán cuando decida actualizarlo, en docs/reports/dashboard/, con avances, pendientes, evidencia y fechas. La raíz contiene el trabajo activo de v2 y archive/v1 conserva el desarrollo anterior.
