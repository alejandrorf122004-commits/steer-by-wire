# Capacidades documentadas del UIM342 para la v2

Revisión: 2026-12-13. Motor de interés: UIM4247CM, encoder incremental. Estado: revisión documental; sin pruebas v2. No extrapolar funciones de CA/AB ni otros drivers al CM.

## Fuentes y alcance

- [Manual UIM342 V6.05 conservado en el proyecto](UIM342_V6.05.pdf). Referencias de página impresas, no índices PDF.
- [Soporte oficial UIM4247CM](https://www.uirobot.com/serve/show-34.html): lista V6.05; descarga del portal con inicio de sesión. No se comprobó identidad binaria con la copia local.
- [Ficha del modelo](https://www.uirobot.com/products/show-10.html).
- [FAQ oficial 46 y 49](https://uirobot.com/faq/list-443/5.html): reporte de posición y referencia inicial de CM frente a CA.
- [FAQ oficial 60](https://www.uirobot.com/faq/list-443/6.html): comportamiento del lazo cerrado tras detenerse; verificar contra firmware del banco.
- [FAQ oficial 64 y 66](https://www.uirobot.com/faq/list-443/7.html): funciones ST0/ST1 obsoletas y recomendación de alternativa a consulta de posición por RTCN.

El manual mezcla referencias a variantes y contiene ejemplos inconsistentes. Documentación no equivale a aceptación por el firmware concreto ni capacidad medida.

## Matriz de capacidades

| Función | Evidencia documental | Consecuencia v2 / comprobación |
|---|---|---|
| Posición relativa y absoluta de trabajo | PA/PR, SP y BG; §§3.2, 6.19–6.21, pp.25,64–66 | Ordenar movimiento con perfil; absoluto de trabajo no implica referencia persistente al apagar |
| Velocidad bidireccional | JV y BG; §6.18 p.63 | Modo JOG; no representa mando de torque |
| Aceleración y frenado | AC/DC, IC[4], SD; §§6.14–6.17 pp.59–62 | Rampas y parada; fijar unidades y comprobar respuesta |
| Posición y velocidad reportadas | MS[0]/MS[1], §§3.8 y 6.25 pp.29–30,70; FAQ46 | Interfaz candidata para segunda medición; confirmar movimiento externo, origen y escala |
| Consignas deseadas | DV, §6.26 p.71 | No confundirlas con mediciones; un ACK de ajuste no demuestra ejecución |
| Lazo cerrado con encoder | IC[6], QE; §3.5 p.27 | Verificar configuración real y resolución; no asumir propiedades de servo de torque |
| Corriente ajustable | MT[1] y reposo MT[2], §6.9 pp.52–54 | Configuración de corriente de fase; no consigna calibrada de torque firmado. Respetar límites específicos del motor |
| Torque bidireccional solicitado | No encontrado en conjunto de instrucciones revisado | No prometer force feedback controlado con este driver; pendiente consulta técnica al fabricante si hace falta |
| Detección de pérdida de seguimiento | QE[1], §3.7 p.28 | Puede reaccionar cuando el usuario vence el centrado; estudiar interacción, sin desactivar protección a ciegas |
| Límites de operación | IC[7], LM; §6.24 p.69 | Límites software dependientes de origen válido; no sustituyen topes ni inhibición independiente |
| Parar / deshabilitar | ST usa SD, MO apaga driver; §§6.10–6.12 pp.55–57 | Parar no equivale a liberar; apagar driver no elimina fricción de reductora |
| Entradas locales | IL/TG/DI; §4 pp.35–37 y §§6.27–6.29 pp.72–74 | Acciones locales de parada o deshabilitación posibles; verificar electrónica, lógica y reacción. No son STO certificado por esta evidencia |
| Alarmas y diagnóstico | ER, IE, RT, MS; TI §6.31 p.76 | Registro de fallos y temperatura de controlador; TI no prueba temperatura de bobinas |
| Reacción automática al perder CAN | No se encontró watchdog/heartbeat/timeout explícito en manual revisado | No asumir parada: comprobar persistencia de JOG/PTP e implementar supervisión apropiada |
| Interpolación PVT | Manual la vincula a variante AB y contiene referencias genéricas BG | No declararla disponible en UIM4247CM sin evidencia específica |
| Freno integrado | Sufijo B en código de producto | CM sin B no implica disponer de freno mecánico; no confundir bloqueo eléctrico con freno |

## Hallazgo determinante para centrado

FAQ60 describe lazo cerrado activo durante giro: tras detenerse, una desviación externa queda registrada y se compensa en el siguiente movimiento, sin volver automáticamente a la posición anterior. No concluir que el eje quede sin esfuerzo: puede mantener corriente y resistencia. No concluir tampoco que una única orden PA=0 proporcione centrado continuo.

Un centrado mediante órdenes nuevas desde la Pi sería un lazo externo de posición sobre un controlador de movimiento. Su respuesta depende de actualización, fricción, corriente, detección de stall y latencia. No es equivalente a ordenar un esfuerzo. Solo considerarlo experimento limitado tras caracterización y análisis de estabilidad; no está seleccionado como solución final.

Para torque reproducible, evaluar interfaz explícita de torque/corriente apropiada al motor y su conmutación, o respuesta técnica del fabricante que documente esa capacidad. Un sensor de torque externo aporta medición, no subsana por sí solo las limitaciones del actuador.

## Encoder y referencia

CM es incremental según fabricante. El nombre PA absoluto se refiere a coordenada de trabajo; no demuestra conocimiento del centro después de apagar. Una referencia externa puede establecerla; en esta arquitectura el AMT podría ayudar al alineamiento inicial si su montaje y rango lo permiten, pero compartir referencia introduce dependencias que se deben registrar.

MS[1] documenta velocidad signed24 y posición signed32, little-endian; MS[0], estado y posición relativa. Establecer unidades usando MT/QE y cotejar con ángulo conocido. No asumir resolución efectiva igual a la resolución física del encoder ni aumentar precisión por cambiar micropasos.

La FAQ recomienda alternativas al sondeo de posición por RTCN; emplear consultas documentadas como candidatas, midiendo carga CAN y frecuencia alcanzable. La afirmación del manual sobre lazo interno de 1 ms no garantiza comunicación a 1 kHz ni respuesta háptica a esa tasa.

## Primer protocolo cuando llegue el motor

No energizar automáticamente para inspección. Comenzar con banco sujeto, eje resguardado, sin manos en acoplamientos, corte accesible y plan de límites definido. No emitir órdenes desde esta revisión.

| ID | Pregunta | Evidencia necesaria |
|---|---|---|
| UIM-T01 | ¿Qué hardware, firmware y configuración tenemos? | Identificación ML/SN y herramienta disponible; volcado de parámetros, fuente, cableado y nodo sin modificar configuración |
| UIM-T02 | ¿MS sigue movimiento externo con driver OFF? | Energizar lógica con driver deshabilitado según procedimiento; registrar posiciones para desplazamientos conocidos, escala y sentido |
| UIM-T03 | ¿Qué ocurre tras reinicio? | Centro y posición antes/después, sin movimiento automático; comparar referencia externa |
| UIM-T04 | ¿Qué hace al perturbarlo después de parar? | Ensayo instrumentado limitado para contrastar FAQ60; registrar posición, corriente configurada y estado |
| UIM-T05 | ¿Cómo actúan corriente de trabajo/reposo y stall? | Lectura inicial y pruebas limitadas aprobadas en protocolo; medir esfuerzo, sin asumir corriente solicitada como torque |
| UIM-T06 | ¿Cómo responde a ST, MO y entrada local? | Tiempos y movimiento residual con carga de banco controlada |
| UIM-T07 | ¿Qué sucede si desaparece CAN o el proceso? | Ensayo aislado con corte local independiente, límites definidos y registro; no realizar en carro |
| UIM-T08 | ¿Qué frecuencia real admite? | Latencia, variación, errores y ocupación CAN para dos motores y consultas |

Antes de ejecutar, completar límites numéricos, instrumental y criterios de aceptación. T01–T03 aportarán información con menor riesgo y deben preceder al feedback activo.

## Preguntas técnicas abiertas para fabricante

Sin enviar mensajes todavía: ¿existe torque/corriente firmado disponible en este CM y firmware? ¿Qué representa exactamente posición/velocidad reportada con MO=0? ¿Existe timeout de comunicación configurable? ¿Qué frecuencia de comandos/lectura recomiendan? ¿Cómo manejar energía regenerada al mover externamente el eje? ¿Curva torque-velocidad para tensión y corriente del montaje?

## Alternativas de actuador y sensor de corriente externo

Consulta de diseño: 2026-12-13. No se selecciona modelo ni se autoriza compra.

Medir corriente de alimentación del UIM no equivale a medir corriente de fase generadora de torque. El driver conmuta y recircula corriente; una lectura DC del bus no determina por sí sola signo o magnitud de torque, especialmente a velocidad cero. Medir fases aporta observación, pero no habilita mando independiente de conmutación o torque en el UIM. En un stepper, torque depende de corriente y ángulo eléctrico entre campo y rotor: controlar solo amplitud no fija torque.

Alternativa con fundamento documental: servomotor PMSM/BLDC de bajo cogging, encoder y driver FOC con modo torque bidireccional, límites, watchdog e interfaz compatibles. Preferir evaluar transmisión directa o reducción baja frente a 50:1 para facilidad de movimiento; selección depende de torque continuo a baja velocidad, pico, inercia, térmica y energía regenerada.

ODrive documenta modo torque y relación aproximada T = Kt*Iq; es ejemplo de arquitectura de driver, no validación de un motor concreto ni certificación de seguridad. Fuente: https://docs.odriverobotics.com/v/latest/control-input-modes.html y https://docs.odriverobotics.com/v/latest/fibre_types/com_odriverobotics_ODrive.html . Selección de componentes: https://newdocs.odriverobotics.com/v/latest/component-selection.html . Gestión regenerativa: https://docs.odriverobotics.com/v/latest/manual/hardware-config.html .

Otro camino posible es motor DC con escobillas y driver bidireccional de corriente con encoder: simplifica conmutación, pero exige evaluar fricción, desgaste, ripple y lazo de corriente. Reutilizar stepper con otro driver requeriría confirmar acceso a bobinas y encoder y capacidad específica de control de ese motor; no asumir que su electrónica integrada sea reemplazable.

Ningún motor hace completamente seguro el volante por sí solo. Definir límites de esfuerzo/velocidad, inhibición independiente, reacción a pérdida de comunicación/encoder y manejo de alimentación/regeneración; validar comportamiento de ambos ejes. STO, si se elige, elimina torque motriz según su diseño, no frena ni centra por sí mismo.

Antes de recomendar referencia exacta: definir presupuesto, alimentación disponible, torque continuo/pico objetivo y necesidades de conexión al simulador/CAN. Mientras tanto mantener UIM como candidato experimental, sin prometer torque controlado mediante un sensor adicional.

## Separación del controlador y acceso eléctrico (búsqueda 2026-12-13)

Conclusión: reutilización con otro driver NO confirmada. No se encontró procedimiento público específico del UIM4247CM para separar electrónica y acceder a bobinas/encoder, ni pinout interno verificable, ni experiencia reproducible de conversión a otro driver en la búsqueda realizada. Esto no demuestra imposibilidad física.

Fuente primaria determinante: [FAQ oficial, pregunta 8](https://uirobot.com/faq/list-443.html). El fabricante indica que el encoder/decoder no está expuesto al usuario en los motores integrados y que el controlador transforma internamente su lectura. Reportar posición por CAN no equivale a disponer de las señales eléctricas del encoder para otro driver.

La [ficha UIM4247CM](https://uirobot.com/products/show-10.html) describe motor, encoder, driver y controlador integrados. El [centro de soporte del modelo](https://www.uirobot.com/serve/show-34.html) lista manual, plano dimensional y CAD; no se obtuvo un plano de conexiones internas. No inferir desmontabilidad eléctrica de tornillos o modelos CAD externos. La copia local del manual no aporta pinout interno de fases/encoder en la revisión realizada.

Se encontró [experiencia de gateway CAN para UIM342](https://ryan.govost.es/blog/uirobot-motor-gateway/): trata integración de comunicaciones y análisis del software, no demuestra sustitución de la electrónica de potencia del UIM4247CM. No clasificarla como un desmontaje mecánico exitoso.

Consultas incluyeron referencia exacta y familia con disassembly, teardown, separate, winding, encoder connector, pinout, términos en español/chino y búsquedas en foros Arduino/SimpleFOC. No se identificó evidencia positiva específica en los resultados revisados.

Siguiente paso documental: consultar al fabricante sobre separabilidad de la placa sin afectar encoder, existencia de terminales A+/A-/B+/B-, interfaz/pinout/alimentación del encoder y parámetros eléctricos de fases. No se envió mensaje alguno. Hasta obtener respuesta o inspección no invasiva del equipo, no seleccionar ni comprar driver de reemplazo sobre esta hipótesis.

## Recirculación y frenado del UIM4247CM

Las páginas 7 y 8 del [manual](UIM342_V6.05.pdf) muestran conexiones externas. Freewheel describe el estado del eje al apagar la etapa de potencia. No se identificó un esquema interno que permita confirmar diodos específicos en el UIM342H02P. [UIROBOT](https://www.uirobot.com/products/show-10.html) declara protección de sobretensión, sin especificar en la ficha la energía de frenado admisible.

Un diodo común en antiparalelo con la alimentación queda bloqueado cuando sube la tensión positiva. Uno en serie puede impedir el retorno hacia la fuente y dejar la energía del lado del controlador. Los diodos de protección contra polarización inversa de fuentes en serie cumplen otra función. No se confirmó que los adaptadores admitan conexión en serie. No se modifica el banco. Falta confirmar con el fabricante la tensión transitoria admisible y el método de gestión de energía recomendado.

Referencias de diseño: [TDK-Lambda, diodos externos](https://blog.uk.tdk-lambda.com/uk/2014/07/18/when-should-external-diodes-be-used-with-a-power-supply/) y [Texas Instruments, energía regenerada y capacitancia](https://www.ti.com/content/dam/videos/external-videos/en-us/8/3816841626001/6265440667001.mp4/subassets/motor_drivers_voltage_margin_and_bulk_capacitance_precision_labs_1.pdf#page=11).

## Ensayo de corriente en reposo con el driver habilitado

UIM4247CM, UIM342H02P, nodo 5 y EG17-G50. Sin orden de giro. Con MO=0 se leyó MT[1]=16 y MT[2]=50 %. Se habilitó el driver una vez y se ajustó MT[1] a 12 y luego a 16. Tras 100 ms por ajuste se verificaron los registros por CAN. Los datos se expresan en hexadecimal.

| MO | MT[1] | DV[1] | Consigna de trabajo | MS[1] posición |
|---|---|---|---|---:|
| 0 | 011000 | 0110000000 | 1,6 A | 210193 |
| 1 | 010C00 | 010C000000 | 1,2 A | 210211 |
| 1 | 011000 | 0110000000 | 1,6 A | 210211 |

Se confirmó MO=0 al terminar y velocidad cero en las muestras. Hubo una diferencia de 18 cuentas entre la lectura inicial y la primera lectura habilitada. No se aisló su causa. El controlador acepta cambios de consigna en reposo sin deshabilitación intermedia. DV[1] expresa la consigna, no la corriente medida. La reducción de reposo puede afectar el esfuerzo. No se comprobó el ajuste durante el giro, el ancho de banda ni un par con signo.

Siguiente ensayo propuesto: medir en un montaje instrumentado el esfuerzo para iniciar el giro con dos consignas, con igual radio, tiempo de espera y sentido. Incluir referencia sin potencia para estimar la contribución pasiva del conjunto.

## Cambio de corriente durante movimiento en ambos sentidos

Se ordenaron +16.000 y −16.000 cuentas (36° nominales por tramo con EG17-G50), a 3.200 cuentas/s y rampas de 1 s. Sin volante ni carga externa. En cada tramo, a los 1,8 s se redujo MT[1] de 1,6 a 1,2 A y a los 3,8 s se restauró a 1,6 A. Los cuatro cambios recibieron acuse y se verificaron leyendo MT[1] y DV[1] sin deshabilitar entre cambios.

En las 1.200 muestras periódicas se registraron tiempo, sentido, posición y velocidad. Entre 1,5 y 4,1 s de cada tramo la velocidad reportada mantuvo su magnitud de 3.200 cuentas/s. Posición inicial 210.211, extremo 226.211 y retorno 210.211. Tras MO=0 se leyeron 210.212 cuentas y velocidad cero. Se comprobó MT[1]=16 y se restauró SP a cero. Traza en la Pi en corriente.zxWpLG/datos.csv.

El resultado demuestra actualización de consigna durante el giro. Queda por medir la corriente física y el esfuerzo de salida. Cambiar la magnitud de la corriente no demuestra capacidad de imponer par con signo. Para comparar dureza, medir el par de arranque con el conjunto fijo, brazo conocido y dinamómetro, incluyendo referencia sin potencia y manteniendo constante el tiempo en reposo.
