# Fuentes propuestas para banco

Registro fotográfico del 15 de diciembre de 2026. Propuesta de Alejandro de usar ambas fuentes unidas; topología todavía sin confirmar. No se ha aprobado ni ensayado su interconexión.

| Fuente | Etiqueta visible | Potencia nominal calculada |
|---|---|---|
| DVE DSA-24PFD-15L FUS 120200 | 12 V DC, 2 A | 24 W |
| Bose S024EM1200180 | 12 V DC, 1800 mA | 21,6 W |

Conexión serie hipotética: 24 V nominales, corriente limitada por la unidad de 1,8 A, hasta 43,2 W nominales si ambas permiten ese modo. No sumar corrientes en serie. Conexión en paralelo no autorizada por documentación disponible; no unir salidas directamente para sumar corriente.

Las etiquetas no demuestran autorización del fabricante para conexión en serie, aislamiento entre salidas y otras conexiones del banco, comportamiento con carga inversa ni absorción de energía regenerada. Clase II no basta para autorizar esta aplicación. Medir tensión y polaridad tampoco demuestra todos esos requisitos.

No comparar directamente los 1,7 A y 2,8 A de fase de motores con los amperios de salida DC de estas fuentes. Dimensionar con potencia consumida real, corriente del bus, picos, rendimiento y regeneración.

Pendientes: confirmar si la intención es serie para obtener 24 V, conseguir documentación de uso en serie, revisar referencias de masa al conectar Pi/CAN/USB, alimentación independiente de Pi a 5 V, protecciones y gestión regenerativa. Si no se confirma compatibilidad, usar una fuente única adecuada de 24 V con capacidad dimensionada para el ensayo.

Fotos conservadas sin modificar. No hay pruebas eléctricas realizadas.

## Antecedente confirmado por Alejandro

Alejandro confirma que utilizó estas dos fuentes en serie, con un motor por vez y sin carga, y que funcionaron satisfactoriamente en esas pruebas. Es un resultado reportado por el usuario; no se dispone todavía de registros de tensión, corriente, velocidad, aceleración, duración ni temperatura.

Este antecedente sustituye la incertidumbre sobre la topología utilizada y la ausencia de uso previo. No demuestra capacidad para ambos motores simultáneos, carga mecánica o frenado exigente. Se adopta como alimentación provisional para planificar la reproducción de condiciones equivalentes. La prueba simultánea queda pendiente, precedida de caracterización de consumo individual y comportamiento de la alimentación.

La conexión reportada es serie: 24 V nominales y límite nominal conjunto de 1,8 A. La aprobación documental para funcionamiento en serie y gestión de regeneración siguen sin confirmar.

## Referencia de consumo aportada posteriormente

Alejandro recuerda un máximo observado de aproximadamente 1 A para el NEMA17 con reductora trabajando en dirección con carga en v1. No hay registro del punto de medida, instrumento, tensión, duración o transitorios; tratar como antecedente, sin equipararlo a corriente de fase ni utilizarlo como máximo garantizado. El consumo del nuevo uso en feedback y del NEMA23 debe medirse por separado antes de la prueba simultánea.
