# Revisión de documentación recibida el 15 de diciembre de 2026

## Archivo y alcance de revisión

La compilación recibida se conserva en [carpeta por fabricante](../manuals/compilacion-2026-12-15/INDICE_Steer_by_Wire_v2.md), con índice original y manifiesto. Los 20 archivos enumerados en SHA256SUMS coinciden con sus hashes. El manual UIM342 coincide byte a byte con la copia existente; se conserva en la compilación para mantener íntegro el paquete recibido. Los originales de Downloads no se movieron.

Se extrajo texto de los 17 PDF para consulta, se revisó el índice completo y se contrastaron los planos específicos de motores/reductoras y la ficha del encoder. No se ha realizado lectura exhaustiva línea a línea de las 674 páginas, revisión geométrica de STEP, ni auditoría del código de ejemplos. Los ejemplos permanecen archivados sin ejecutar y no se adoptan como implementación v2. La integridad SHA-256 no demuestra procedencia oficial por sí sola; las URLs de procedencia son las declaradas en el índice recibido.

## Información nueva y correcciones

- Planos UIROBOT: UIM4247CM 0,44 N·m, 1,68 A y rotor 75 g·cm²; UIM5756CM 1,2 N·m, 2,8 A y rotor 300 g·cm². Difieren de páginas de producto. Registrar fuente/variante en cada cálculo; no mezclar cifras sin indicar su origen.
- Comparación ilustrativa con los planos y eficiencia 0,94: NEMA17 con 50:1 da 20,68 N·m y NEMA23 con 20:1 da 22,56 N·m, diferencia aproximada +9,1 %. Sustituye el +17 % anterior cuando se usa esta pareja de planos. Son productos de torque de retención, no capacidad dinámica ni torque útil garantizado. La EG17 sigue limitada a 10 N·m admisibles y 20 momentáneos.
- Fichas originales de EG17-G50 y EG23-G20-D8 recibidas: cierran el pendiente de descarga de esos PDF. Entrada nominal 3000 rpm, máxima 6000; límites de salida 10/20 y 30/60 N·m respectivamente. Duración admisible del pico no especificada.
- AMT212F-V: 14 bits, una vuelta, RS-485 con velocidad ajustable; fábrica 115200 bps, no 2 Mbps. Resolución 0,02197 grados no equivale a precisión; precisión típica publicada 0,2 grados. Conector y cable de montaje deben comprobarse físicamente.
- HAT: esquema/manual documentan opciones de cristal y transceptores de generaciones distintas. La revisión Rev2.1 no basta para seleccionar automáticamente oscilador ni ficha de transceptor.
- El índice recibido afirma que Alejandro confirmó UIM342C en dirección. Esa confirmación no consta en la conversación disponible. Mantener modelo exacto pendiente y no adoptar hipótesis C04/C08 como dato de inventario.

## Lo necesario para esta etapa

| Pendiente | Para qué sirve | Impide avanzar en |
|---|---|---|
| Foto legible del cristal y transceptor CAN del HAT | Elegir configuración y límites correctos | Configuración CAN reproducible |
| Sistema operativo, acceso a Pi, servicios y configuración efectiva | Evitar órdenes automáticas e iniciar entorno nuevo | Conexión controlada de actuadores |
| Identificación ML/serie/firmware de cada controlador | Elegir tabla de protocolo y límites de variante | Configuración y movimiento de cada motor |
| Medidas de tensión, polaridad, consumo individual y comportamiento del bus DC | Caracterizar fuentes usadas en serie | Ampliar carga y probar ambos motores juntos |
| Soportes, acoples, corte de potencia y multímetro disponibles | Preparar ensayo limitado y repetible | Primer movimiento documentado |
| Llegada del AMT, cable y adaptación al eje | Preparar lectura RS-485 y montaje | Pruebas con sensor principal; no bloquea inventario CAN |
| Contratos de señales, estados y límites de ensayo | Vincular arquitectura nueva con criterios verificables | Implementación de control y habilitación |

## Pendientes posteriores

Curvas torque-velocidad y térmica, reacción a pérdida CAN, lectura del encoder con fases apagadas, frecuencia efectiva y jitter, regeneración, fricción/holgura y reversibilidad, inercia de reductoras referida a un eje, torque objetivo del volante, masa/inercia y transmisión real a ruedas. No es necesario esperar a conseguir todos para inspeccionar la Pi y preparar lecturas, pero sí resolver los pertinentes antes de exigir carga o cerrar control de feedback.

No se encontró nueva evidencia de modo torque firmado ni acceso documentado a bobinas/encoder. El feedback con UIM sigue como cuestión abierta. CAD de reductoras y encoder pendientes, útiles para diseño mecánico posterior y sin bloquear las primeras lecturas.
