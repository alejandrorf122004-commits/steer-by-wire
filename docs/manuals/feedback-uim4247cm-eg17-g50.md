# Conjunto de feedback disponible

Registro del 15 de diciembre de 2026. Estado de ensayo pendiente.

Las tres fotografías aportadas confirman motor UIROBOT UIM4247CM, etiqueta de alimentación 24–48 VDC / 1,7 A, controlador marcado UIM342H02P y reductora STEPPERONLINE EG17-G50. La inscripción 5332 se conserva como marca visible sin atribuirle significado de firmware. La identificación de placa no demuestra funciones ni versión instalada.

## Documentación conservada

- [Manual UIM342 V6.05](UIM342_V6.05.pdf), copia existente que se conserva sin duplicar. Incluye protocolo CAN, conexionado, configuración, instrucciones de movimiento, diagnóstico y corriente.
- [Revisión funcional del controlador](uim342-capacidades-v2.md), con referencias de páginas, capacidades y ensayos pendientes.
- [Copia de página oficial del motor](UIM4247CM-fabricante.html), descargada el 15 de diciembre. Fuente https://www.uirobot.com/products/show-10.html . Archivo HTML de consulta, no ficha PDF ni garantía de visualización sin recursos externos.
- [Evidencia física](../evidence/2026-12-15-feedback-identificacion/README.md).

## Fuentes y descargas pendientes

| Componente | Fuente | Estado |
|---|---|---|
| Motor integrado | https://www.uirobot.com/serve/show-34.html | Portal de manuales y planos; descargas con acceso restringido según revisión previa |
| Reductora | https://files.omc-stepperonline.com/EG17-G50_Full_Datasheet.pdf | Descarga intentada el 15 de diciembre, bloqueada por comprobación de acceso; PDF no archivado |
| Reductora | https://www.omc-stepperonline.com/eg-series-planetary-gearbox-gear-ratio-50-1-backlash-20-arc-min-for-nema-17-stepper-motor-eg17-g50 | Página técnica consultable por buscador; descarga directa bloqueada |
| Controlador UIM342H02P | Manual de familia UIM342 | No se obtuvo ficha independiente de esta revisión exacta; verificar correspondencia mediante identificación y parámetros |
| Motor | Curva torque-velocidad del UIM4247CM exacto | No localizada; no extrapolar torque de retención a velocidad |

## Consecuencias para el diseño

La reductora identificada es 50:1. Su presencia no decide que se utilice en el volante. Se comparará fricción, facilidad de movimiento externo, holgura y velocidad con transmisión directa. Datos publicados de familia y cálculos están en el estudio de hardware de feedback.

El UIM documenta movimiento por posición y velocidad y configuración de corriente de fase. No se encontró una orden de torque firmado. Por ello el conjunto continúa como candidato para caracterización, sin dar por resuelta la generación de feedback. La corriente nominal impresa no equivale a corriente medida del bus ni a torque disponible en la mano.

La siguiente inspección debe registrar conectores y cableado, alimentación, firmware, nodo CAN, parámetros y reductora instalada. No hay resultados físicos todavía.

## Organización

Las fotos originales se conservan con nombres descriptivos en evidencia. Los manuales originales quedan en docs/manuals y las conclusiones propias en Markdown, con fuentes y pendientes. No se reorganizan carpetas ajenas al proyecto. Mantener redacción técnica natural y atribuciones de fabricantes y autores.
