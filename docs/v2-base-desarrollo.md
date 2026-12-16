# Steer-by-Wire v2: base de desarrollo

Fecha de corte: 2026-12-13. Rama de trabajo: v2. Estado: definición y caracterización; sin validación física v2.

## Acuerdos y alcance

- Conservar Raspberry Pi Zero 2 W y HAT CAN MCP2515. El repositorio identifica WVS-14882; verificar configuración física antes de integrar RS-485.
- Dirección: NEMA 23 UIRobot con reductora y CAN. Modelo y relación pendientes del profesor; el usuario espera información esta semana, sin día confirmado.
- Feedback activo sin resortes: reutilizar UIM4247CM. Reductora EG17-G50 50:1 disponible según referencia del CAD; uso en feedback todavía por decidir.
- AMT212F-V principal, en camino; montaje directo al eje del volante propuesto. Recorrido deseado: ±90°, 180° totales.
- Objetivos: mejorar medición y respuesta frente a síntomas del AS5600, feedback y modo simulador. No atribuir todavía una causa demostrada a los problemas v1.
- Hasta aproximadamente febrero de 2027 no hay acceso al carro: trabajar en banco, sin equiparar sus resultados a validación vehicular.
- Conservar evidencia v1 y respaldar configuración real de la Pi, servicios y calibración.
- **Software v2 desde cero:** no portar, adaptar ni usar código de v1 como base de implementación. La v1 queda solo como referencia histórica para comprender hardware, fallos observados y decisiones previas. Antes de tocar la Pi, identificar y neutralizar cualquier arranque automático que pudiera accionar motores; no borrar la instalación histórica.

## Mejoras aceptadas para desarrollar progresivamente

La aceptación incorpora objetivos; no demuestra viabilidad ni fija componentes o fechas.

| ID | Trabajo previsto | Dependencia principal |
|---|---|---|
| V2-01 | Medición AMT y comprobación cruzada con encoder del motor | Lectura real accesible, sincronización y calibración |
| V2-02 | Caracterización y control de feedback, centrado y amortiguamiento | Capacidad del driver y transmisión |
| V2-03 | Registro sincronizado de órdenes, mediciones, eventos y configuración | Modelo común de datos y reloj |
| V2-04 | Medición en salida real de dirección | Mecánica del carro y selección de sensor |
| V2-05 | Supervisor independiente e inhibición | Definición de fallos y estados de cada subsistema |
| V2-06 | Perfiles configurables y límites virtuales | V2-02; no sustituyen límites físicos |
| V2-07 | Banco con carga ajustable e inyección de fallos | Instrumentación y límites de ensayo |
| V2-08 | Reproducción de registros para comparar software | V2-03; reproducir datos no reproduce la física |
| V2-09 | Calibración guiada y verificable | Referencias de centro, sentido y rango |
| V2-10 | Medición de torque del volante | Selección e integración de transductor |
| V2-11 | Modo simulador y force feedback del PC | Protocolo, sistema operativo y juegos objetivo |

## Arquitectura preliminar de software

Separar adaptadores de hardware, estado del volante, control de feedback, modo vehículo, modo simulador, supervisor y registro. Son responsabilidades lógicas: no se ha decidido que sean procesos separados.

Los adaptadores entregarán datos con unidad, origen, tiempo y validez. El supervisor autorizará operación según estado y fallos. Los modos compartirán medición y feedback; la selección será explícita y deberá impedir órdenes simultáneas incompatibles. Las interfaces, frecuencias y estados seguros todavía requieren especificación.

Dos sensores permiten detectar desacuerdo; no identifican por sí solos cuál falló. Documentar fallos comunes, posición de cada sensor y elementos mecánicos no observados. Pi y HAT conservados no implican redundancia de cómputo o comunicaciones.

### Reinicio del desarrollo de software

La implementación v2 comenzará en un espacio nuevo y con diseño propio. Primero se definirán requisitos, estados, interfaces, modos de fallo, límites temporales y pruebas. Después se elegirá lenguaje, estructura de módulos y despliegue según esas necesidades. No se decide todavía tecnología, tasas de control ni si algún bloque correrá como proceso separado.

La inspección de v1 en la Raspberry Pi tiene un propósito acotado: inventariar servicios y autoarranque, recuperar configuración necesaria para evitar conflictos y preservar una vía de restauración. No se reutilizarán sus módulos, controladores, protocolos de aplicación ni estructura. Cualquier aprendizaje extraído se registrará como requisito o evidencia y se volverá a diseñar para v2.

Primer artefacto: una especificación de arquitectura v2 que incluya límites del sistema, actores/modos (banco, simulador y vehículo como objetivo futuro), bloques lógicos, contratos de datos y fallos/estados seguros. El primer código se escribirá solo después de revisar esa especificación.

## Método de ingeniería y aprendizaje

Cada decisión debe enlazar requisito, alternativas, cálculo o argumento, implementación, ensayo y evidencia. Explicar teoría y práctica de hardware, software, control, tiempos, comunicaciones y recuperación; registrar también limitaciones útiles para tesis y entrevistas.

Orden de desarrollo: caracterizar componentes, definir interfaces y criterios, integrar con límites, probar fallos y preparar ensayos en carro. No asignar umbrales ni fechas sin fundamento.

## Documentación y pendientes

La documentación activa de v2 está en docs/ y su hardware en hardware/. El código, pruebas, servicios y tesis heredados se conservan en archive/v1/. La estructura de implementación v2 se definirá con su arquitectura. Reportes para el dashboard solo cuando el usuario los solicite, en docs/reports/dashboard/, con avances, decisiones, pendientes, bloqueos, evidencia y fechas acordadas.

| Pendiente | Responsable/aporte | Cuándo hace falta |
|---|---|---|
| Modelo y reductora NEMA 23 | Profesor mediante usuario | Dimensionar dirección |
| Alimentación y configuración efectiva del NEMA 17, firmware y parámetros | Lectura en banco; usuario facilita acceso/datos | Comparar con manual y planear ensayos |
| Radio y masa/inercia del volante, transmisión física y topes | Medidas y fotos del usuario cuando estén disponibles | Dimensionar esfuerzo y dinámica |
| Torque deseado y rapidez de giro del volante | Definir conjuntamente | Comparar transmisión directa y reductora |
| Curva torque-velocidad del modelo exacto | Buscar fabricante; solicitar ficha si no está publicada | Dimensionamiento dinámico |
| Datos reales de encoder por CAN | Manual y ensayo de lectura, sin confundir consigna con medición | V2-01 |
| PC, sistema operativo y simulador objetivo | Usuario, más adelante | V2-11 |

Avisar de cada evidencia faltante indicando propósito y si bloquea. No pedir de nuevo la referencia UIM4247CM ya entregada. No inventar fotos, resultados o confirmaciones de montaje.

## Primer estudio

Ver [hardware y cálculos iniciales](diagnostics/v2-feedback-hardware-2026-12-13.md).

## Perfiles y autoría del volante (2026-12-13)

- Sensación objetivo: aproximarse a conducción de carro normal. Incorporar perfiles configurables suave, normal y deportivo; parámetros de torque, centrado y amortiguamiento por definir y validar. Mayor resistencia no demuestra mayor precisión. Todos compartirán los límites de seguridad del hardware; cambios de perfil con transición gradual por diseñar.
- El usuario confirma que las 950 rpm de la v1 corresponden al eje del motor: equivalen a 19 rpm y 114 grados/s en salida con relación 50:1. Condiciones de carga y alimentación pendientes de documentar.
- Motores no disponibles hoy; el usuario espera tenerlos esta semana, sin día fijado.
- El diseño del volante mostrado en 3DEXPERIENCE como «Manubrio 2» es de la compañera Laura Daniela, estudiante de Ingeniería Mecatrónica; apellidos pendientes de confirmar. No atribuir ese diseño a Alejandro.
- Según declaración del usuario, los desarrollos propios restantes son de Alejandro salvo indicación posterior. Conservar atribuciones ya existentes de componentes de fabricante y recursos externos; esta declaración no las sustituye.
- CAD del volante pendiente de exportación y recepción. Al incorporarlo conservar original, procedencia, revisión y autoría en el README del conjunto y referencias relevantes. Las adaptaciones posteriores tendrán su autor y descripción separados del diseño original. La captura no permite obtener escala, diámetro ni masa.

### Recepción de CAD del volante

El 2026-12-13 se recibió y archivó el 3DXML de Manubrio 2 en [steering-wheel-v2](../hardware/cad/assemblies/steering-wheel-v2/README.md), con autoría de Laura Daniela y copia comprobada por SHA-256. Esto reemplaza el estado anterior de recepción pendiente para el 3DXML; STEP, apellidos y revisión geométrica continúan pendientes.

El STEP AP214 del volante se recibió y archivó en hardware/cad/exports/step/SBW-A02_steering-wheel_v02.step. Reemplaza el pendiente de recepción STEP; continúan pendientes revisión geométrica, dimensiones y apellidos de la autora.

Radio de agarre preliminar confirmado por Alejandro: aproximadamente 118,94 mm (0,11894 m), derivado de dX en CAD con vertical por futuro eje y punto aproximado de apoyo de mano. Ver evidencia dimensional del volante. No hay objetivo de torque aprobado todavía.

## Revisión documental del UIM antes de cerrar arquitectura

[Capacidades UIM342 para v2](manuals/uim342-capacidades-v2.md): posición/velocidad y ajuste de corriente documentados; modo torque firmado no encontrado. FAQ60 condiciona centrado continuo tras detenerse; comprobar comportamiento del firmware. Consulta MS candidata para segunda medición; watchdog CAN sin confirmar. Pruebas de identificación y lectura precederán a feedback activo.

Candidato económico investigado: [Flipsky Mini FSESC4.20](diagnostics/v2-flipsky-mini-fsesc420-evaluacion.md). Hay antecedentes CAN/FFB con BLDC y encoder; pueden requerir modificaciones. No seleccionado, no compatible directamente con stepper UIM ni con RS-485 del AMT como entrada ABZ.

## Estado físico confirmado el 15 de diciembre de 2026

Alejandro dispone de ambos motores, caja de dirección y Raspberry Pi. Se reemplaza la espera de recepción de motores por identificación y preparación de banco. Modelo/driver/reductora del motor nuevo, fuente, disponibilidad HAT/cables y llegada del AMT pendientes de documentar. [Hoja de ruta actualizada 15–20 diciembre](plan-semanal-v2-2026-12-14.md). Ningún ensayo v2 ejecutado todavía en este chat.

## Identificación del actuador de dirección, 15 de diciembre

Las fotos confirman UIM5756CM (24–48 VDC, 2,8 A) y reductora EG23-G20-D8 (20:1). Sustituyen el pendiente de referencia del motor y reductora. Modelo exacto del controlador, firmware y capacidades físicas siguen pendientes. Ver [dossier](manuals/direccion-uim5756cm-eg23-g20-d8.md).

## Pi y HAT confirmados, 15 de diciembre

Alejandro confirma Pi Zero 2 W de v1. Foto del HAT confirma serigrafía RS485 CAN HAT Rev2.1 y bornes CAN/RS-485; identificación comercial WVS-14882 procede del registro previo. Ver [evidencia y pendientes](evidence/2026-12-15-rpi-hat-identificacion/README.md). No inferir frecuencia del cristal de esta fotografía.

## Fuentes propuestas, 15 de diciembre

DVE 12 V/2 A y Bose 12 V/1,8 A disponibles por fotos. Uso conjunto propuesto, conexión y compatibilidad pendientes; no marcar alimentación de banco validada. Ver [registro](evidence/2026-12-15-fuentes-banco/README.md).

### Antecedente de alimentación confirmado

Alejandro utilizó las fuentes DVE y Bose en serie, con un solo motor por vez y sin carga, con funcionamiento satisfactorio reportado. Se considera antecedente de banco, sin mediciones disponibles. Ensayo de ambos motores simultáneamente previsto, todavía sin ejecutar ni fechar. Caracterizar consumo individual antes de decidir condiciones simultáneas.

## Documentación recibida, 15 de diciembre

Se reciben planos de motores, fichas originales de reductoras, documentación de HAT/Pi/AMT y herramientas de referencia. Ver [revisión del paquete](diagnostics/v2-revision-paquete-documental-2026-12-15.md). Torque de retención según planos 0,44 y 1,2 N·m; comparación ilustrativa con reducción y eficiencia pasa a +9,1 %, sin constituir torque dinámico. Identificación del controlador de dirección sigue pendiente pese a afirmación del índice externo.

## Acuerdos al cierre del 15 de diciembre de 2026

- Primera actividad del miércoles 16: revisar Raspberry Pi con potencia de motores desconectada, identificar sistema operativo, acceso, servicios de autoarranque y configuración efectiva. Preservar instalación histórica y preparar software v2 desde cero.
- Alejandro informa marcado 12.000 en cristal del HAT; se registra como 12 MHz reportados por inspección del usuario. Transceptor específico sigue pendiente.
- AMT llegó al casillero en Doral el 15; llegada física al banco estimada por Alejandro en 3–4 días, sin confirmación de entrega.
- Antecedente v1 reportado por Alejandro: NEMA17 con reductora, utilizado para dirección bajo carga, consumía como máximo observado aproximadamente 1 A en la condición que recuerda como más exigente. Punto de medida, instrumento, tensión efectiva, perfil, duración y captura no documentados; no atribuir esa cifra a corriente de fase ni a pico instantáneo medido. No es un límite garantizado.
- La menor carga prevista para feedback podría reducir parte de la demanda, pero consumo depende también de corriente de mantenimiento, perfil de movimiento y trabajo contra la mano. Medir en la configuración nueva. El antecedente no demuestra capacidad de las fuentes para los dos motores simultáneamente ni dimensiona el NEMA23.


## Separación del repositorio

La raíz de la rama v2 presenta exclusivamente esta versión. Los activos históricos se trasladan a archive/v1, conservando su estructura interna. El historial Git y main se mantienen.
