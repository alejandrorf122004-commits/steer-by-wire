# Actuador de dirección UIM5756CM y EG23-G20-D8

Identificación física del 15 de diciembre de 2026. Sin ensayo de banco todavía.

## Equipo identificado

| Elemento | Evidencia | Estado |
|---|---|---|
| Motor UIROBOT UIM5756CM | Etiqueta fotografiada, 24–48 VDC / 2,8 A | Confirmado visualmente |
| Reductora STEPPERONLINE EG23-G20-D8 | Grabado fotografiado | Confirmado visualmente |
| Controlador integrado | Etiqueta posterior deteriorada | Familia UIM342 como referencia documental; modelo exacto y firmware pendientes |

No interpretar la etiqueta deteriorada como confirmación de UIM342C ni extrapolar la referencia UIM342H02P del conjunto de feedback.

## Archivo técnico y procedencia

- [Página original del motor conservada](UIM5756CM-fabricante.html), descargada el 15 de diciembre de 2026 desde https://uirobot.com/products/show-17.html . Puede requerir recursos externos para visualizarse completamente.
- [Manual UIM342 V6.05 existente](UIM342_V6.05.pdf). Manual de familia, no confirmación de versión de firmware instalada. Consultar posición, velocidad, rampas AC/DC/SD, ST, MO, MT, MS, alarmas y conexionado; verificar cada capacidad contra el equipo real.
- Soporte específico del motor https://www.uirobot.com/serve/show-38.html . Quedan pendientes los planos y manuales descargables específicos que requieran acceso al portal.
- [Catálogo DOLD de reductoras, versión 2024](DOLD-planetary-gearboxes-2024.pdf), descargado desde https://www.dold-mechatronik.de/documents/Datenblaetter/Planetengetriebe/Datenblatt_Planetengetriebe_de.pdf . Fuente secundaria, página impresa 30 para S-EG23-G20-D8. Tiene una inconsistencia en el encabezado (10:1) frente al cuerpo y tabla (20:1). No trasladar su valor de inercia sin confirmar unidad y eje de referencia.
- Fuente primaria de la reductora https://www.omc-stepperonline.com/eg-series-planetary-gearbox-gear-ratio-20-1-backlash-20-arc-min-for-8mm-shaft-nema-23-stepper-motor-eg23-g20-d8 . Ficha individual original pendiente de archivo.
- [Fotos recibidas](../evidence/2026-12-15-direccion-identificacion/README.md).

## Datos de diseño y límites de su interpretación

El fabricante del motor publica NEMA 23 / 57 mm, encoder incremental, CAN, torque de retención de 1,26 N·m, corriente nominal 2,8 A y alimentación 24–48 VDC. La descripción de la página contiene texto genérico de otros tamaños y rangos de corriente; dar prioridad a etiqueta y especificación del modelo. No usar el rango genérico de corriente como autorización para superar 2,8 A.

La referencia de reductora corresponde a reducción 20:1 y entrada para eje de 8 mm. El catálogo secundario indica eficiencia 94 %, holgura sin carga ≤20 minutos de arco, torque máximo admisible 30 N·m y momentáneo 60 N·m. Confirmar revisión con ficha primaria antes de dimensionamiento final. Estos valores son límites de reductora, no torque garantizado del conjunto.

Relaciones cinemáticas para N=20:

- Velocidad de salida n_s = n_m / 20.
- Velocidad angular de salida en grados/s = 6 n_m / 20 = 0,3 n_m, con n_m en rpm.
- A 950 rpm de motor, salida teórica 47,5 rpm o 285 grados/s. Es una conversión ilustrativa; no es velocidad comprobada del nuevo motor.
- Aceleración angular de salida = aceleración angular del motor / 20, sin considerar flexibilidad ni holgura.
- Torque de salida aproximado durante accionamiento = eficiencia × 20 × torque dinámico del motor. El torque dinámico requiere curva o ensayo a tensión y velocidad conocidas.

Con 1,26 N·m de retención y eficiencia ilustrativa 0,94, el producto sería 23,69 N·m. No representa torque continuo medido, torque a velocidad ni capacidad de dirección validada. La comparación con v1 necesita carga, alimentación, temperatura, inercia y perfil de aceleración.

## Pendientes antes de cerrar el diseño

1. Identificar controlador y firmware por lectura, sin depender de la etiqueta dañada.
2. Archivar curva torque-velocidad específica, plano dimensional y ficha original de la reductora; no se han obtenido todavía.
3. Registrar fuente, cableado, nodo, bitrate, corriente configurada, micropasos, resolución del encoder y rampas.
4. Diferenciar posición del encoder, consigna y posición real de salida. El encoder del motor no observa holgura, deslizamiento ni fallos posteriores a su eje.
5. Verificar paradas, deshabilitación, reinicio y pérdida CAN en banco según protocolo.
6. Medir relación con la caja de dirección del vehículo, esfuerzo requerido, recorrido e inercia antes de fijar objetivos dinámicos.

Esta identificación sustituye el pendiente de referencia del NEMA 23 y de su reductora. No demuestra funcionamiento ni modifica la decisión de desarrollar el software v2 desde cero.
