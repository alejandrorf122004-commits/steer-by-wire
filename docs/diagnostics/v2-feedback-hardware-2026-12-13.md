# V2: hardware de feedback y cálculos iniciales

Consulta: 2026-12-13. Investigación documental, no ensayo. No se modificó hardware ni software de control.

## Fuentes

- S1: [UIRobot UIM4247CM](https://www.uirobot.com/products/show-10.html).
- S2: [Soporte oficial UIM4247CM](https://uirobot.com/serve/show-34.html). Lista Manual_UIM342 V6.05; el portal indica inicio de sesión para descargas. Ya existe [UIM342_V6.05.pdf](../manuals/UIM342_V6.05.pdf) en el repositorio; no se descargó otra copia ni se verificó identidad binaria con el portal.
- S3: [StepperOnline EG17-G50](https://www.omc-stepperonline.com/eg-series-planetary-gearbox-gear-ratio-50-1-backlash-20-arc-min-for-nema-17-stepper-motor-eg17-g50).

## Hallazgos y límites

S1 identifica motor integrado con driver, controlador y encoder incremental; CAN, torque de retención 0.43 N·m, corriente nominal 1.7 A y alimentación 24–48 V. Anuncia hasta 3000 rpm y modos posición/velocidad. Estos extremos no constituyen un punto simultáneo de operación ni una curva torque-velocidad. No se encontró una curva verificable del modelo exacto en esta búsqueda; no sustituirla por otro NEMA 17.

S3 declara relación 50:1, eficiencia 94%, holgura sin carga <=20 minutos de arco y torque máximo permisible 10 N·m, momentáneo 20 N·m. Son especificaciones de catálogo, no mediciones del montaje. La eficiencia publicada no demuestra eficiencia en retroaccionamiento ni facilidad para girar a mano.

El manual local V6.05 documenta QE (sección 6.7, páginas impresas 49–50), MT (6.9), MS (6.25) y DV (6.26). QE configura parámetros del encoder, no demuestra por sí mismo acceso a su posición instantánea. DV devuelve valores deseados: no emplearlo como segundo sensor. Verificar semántica de MS, escalado, versión y lectura física antes de declarar redundancia.

MT permite configurar corriente de trabajo; ello no demuestra una interfaz de torque firmado, calibrado y con ancho de banda apto para feedback. El manual tiene inconsistencias en ejemplos QE: no copiar tramas sin revisar campos y comprobar respuesta. Los rangos genéricos del driver no autorizan exceder límites del motor específico.

## Cálculos cinemáticos reproducibles

Definir N = velocidad del motor / velocidad del volante. Para conexión rígida ideal con N=50:

- n_motor = N * n_volante.
- n_volante [rpm] = velocidad angular del volante [grados/s] / 6.
- Centro a extremo: 90/360 = 0.25 vueltas del volante; el motor gira 12.5 vueltas.
- Extremo a extremo: 180/360 = 0.5 vueltas del volante; el motor gira 25 vueltas.

| Giro del volante (ejemplo, no requisito) | Motor con 50:1 |
|---|---|
| 90 grados en 1 s, velocidad media | 750 rpm medias |
| 90 grados en 0.5 s, velocidad media | 1500 rpm medias |
| 180 grados en 0.5 s, velocidad media | 3000 rpm medias |

Un movimiento que arranca y termina en reposo tendrá un pico de velocidad mayor que su media. El último caso ya alcanza en promedio el máximo anunciado del motor; no es un ensayo autorizado ni prueba de capacidad.

Si las 950 rpm observadas en v1 eran del motor, con 50:1 corresponden a 19 rpm de salida = 114 grados/s. Recorrer 180 grados tomaría 1.58 s a velocidad constante, sin aceleración. Confirmar eje de referencia y condiciones de aquel ensayo.

## Torque, fuerza e inercia

Para transmisión motriz aproximada: T_salida = eficiencia * N * T_motor. No es un modelo de fricción estática o retroaccionamiento.

Sustituir el torque de retención como si fuera dinámico daría 0.94 * 50 * 0.43 = 20.21 N·m: cálculo ilustrativo que supera los 10 N·m permisibles publicados de la caja. NO es torque disponible ni ajuste admisible. Incluso 20.21 excede el valor momentáneo publicado; hacen falta curva, límites de corriente, temperatura y margen mecánico.

F_tangencial = T_volante / radio_volante. Falta el radio y el objetivo de esfuerzo para obtener fuerzas relevantes.

La contribución ideal de la inercia del rotor vista desde el volante es J_reflejada = N² * J_motor: 50² = 2500 veces la del rotor aislado. Esto no significa 2500 veces la inercia total del volante; faltan volante, acoplamientos, engranajes, fricción y control activo. Es una razón para evaluar transmisión directa o menor reducción.

La holgura de catálogo equivale a 20/60 = 0.333 grados sin carga. Debe medirse junto con elasticidad e histéresis; afecta comparación entre sensores situados a ambos lados de la caja.

## Estudios necesarios antes de elegir transmisión

1. Medir objetivo de torque, radio, inercia y rapidez de giro; comparar directo frente a reducción.
2. Verificar si existe mando de torque apropiado; no derivar un controlador háptico de una consigna de posición sin análisis y límites.
3. Caracterizar torque-velocidad y temperatura bajo alimentación conocida; si no hay curva del fabricante, diseñar ensayo instrumentado.
4. Modelar inicialmente J*theta_ddot + b*theta_dot + fricción = torque_usuario + torque_motor. Identificar parámetros y limitaciones.
5. Evaluar ley de efecto T_obj = -k*theta - c*theta_dot, con unidades SI, saturación y límites de variación. k y c todavía sin elegir; estabilidad debe incluir retardos y muestreo.
6. Medir latencia, variación temporal y carga CAN/RS-485 antes de fijar frecuencias y timeouts. Decidir distribución Pi/microcontrolador con esos resultados.
7. Analizar retorno de energía al driver/fuente cuando el usuario mueve el motor. Confirmar límites del fabricante antes de pruebas activas.

Criterio: ninguna selección de reductora o afirmación de calidad de feedback queda cerrada con este estudio. El siguiente entregable es un protocolo de caracterización con instrumental, límites y criterios previos al ensayo.

## Revisión de velocidad, aceleración y feedback (2026-12-13)

### Velocidad

S1 anuncia hasta 3000 rpm del motor. Con N=50 eso corresponde a 60 rpm de salida = 360 grados/s. Sin reductora corresponde a 18000 grados/s del eje: referencia de catálogo, nunca velocidad de ensayo del volante. No garantiza torque útil a esas velocidades.

| Referencia | Eje directo | Salida 50:1 |
|---|---|---|
| 3000 rpm del motor, catálogo | 3000 rpm; 18000 grados/s | 60 rpm; 360 grados/s |
| 950 rpm del motor, observación v1 por confirmar | 950 rpm; 5700 grados/s | 19 rpm; 114 grados/s |

A 3000 rpm de motor, 90 grados de salida con caja tardarían 0.25 s y 180 grados, 0.5 s, solamente a velocidad constante. Aceleración y frenado aumentan el tiempo. Una orden aceptada por el protocolo no demuestra que el motor pueda ejecutarla con carga.

### Aceleración

Manual V6.05: AC, sección 6.14, p.59; DC, sección 6.15, p.60. IC[4]=0: 1…65000000 pulsos/s²; IC[4]=1: 1…60000 ms. Son rangos de parámetros, no aceleraciones mecánicas garantizadas. LM[7], límites de operación y configuración efectiva también deben revisarse. No confundir un tiempo programado de rampa con una respuesta medida.

Con m = microstepping y P = 200*m pulsos/vuelta:

- alpha_motor [grados/s²] = AC * 360/P, para IC[4]=0.
- alpha_salida = alpha_motor/N.
- aceleración [rpm/s] = AC * 60/(P*N), referida al eje considerado.
- Con IC[4]=1 y rampa lineal: alpha_media = cambio de velocidad / tiempo. Confirmar semántica de tiempo para cambios de consigna en firmware real.

Ejemplo de conversión únicamente: m=16, P=3200 y AC=32000 pulsos/s² dan 3600 grados/s² del motor y 72 grados/s² en salida 50:1. No es un ajuste propuesto ni capacidad demostrada.

Para una misma alpha_motor realizable, la caja divide alpha_salida entre 50. Sin embargo, quitar la caja cambia la carga reflejada; no permite asegurar que se mantenga esa alpha_motor.

La aceleración físicamente disponible depende de torque dinámico e inercia: alpha = (T_disponible - T_carga - T_fricción)/J_equivalente, todo referido al mismo eje. Faltan curva, carga, inercia y temperatura para dar un máximo numérico defendible.

Para un movimiento desde reposo hasta reposo de ángulo D, aceleración simétrica a y límite de velocidad w, sin jerk y con salida en unidades coherentes:

- Si D <= w²/a: perfil triangular, t = 2*sqrt(D/a).
- Si D > w²/a: perfil trapezoidal, t = D/w + w/a.

Estas ecuaciones permiten evaluar el recorrido ±90° una vez fijadas y medidas a y w. Los ejemplos de velocidad constante no sustituyen este cálculo.

### Qué corriente podemos mandar

Corrección de referencia interna: MT es sección 6.9, página impresa 52, no 6.8 (SY). MT[1] configura corriente de trabajo y MT[2] porcentaje de corriente en reposo. El rango genérico 0.5…8 A del manual cubre una familia: no corresponde al límite admisible del UIM4247CM de 1.7 A nominal. No enviar valores genéricos máximos.

Sí hay regulación interna de corriente y ajuste de amplitud. No se encontró un modo documentado de consigna de torque firmado en N·m o corriente de eje de torque, apropiado para usarlo como actuador háptico. No afirmar que MT[1] sea un lazo rápido de torque. Corriente de fase, corriente de la fuente y torque son magnitudes distintas.

### Alternativas para feedback

1. Caracterizar el controlador integrado: comprobar lectura de movimiento externo, corriente, latencia, límites y comportamiento al mover el eje. Si es viable, estudiar centrado limitado mediante posición/impedancia aparente, con medición de esfuerzo y análisis de estabilidad. No equivale a torque controlado; puede sentirse rígido, presentar oscilaciones o depender del error de posición.
2. Para feedback con torque definido y efectos del simulador, evaluar actuador/driver con modo de torque bidireccional o control de corriente adecuado al motor, sensado y ancho de banda documentados. Un motor paso a paso necesita conocer y controlar el ángulo eléctrico; no basta alimentar sus bobinas con una corriente constante arbitraria.
3. Una realimentación con sensor de torque puede medir esfuerzo y ayudar a cerrar un lazo externo, pero no crea autoridad ni velocidad de control que el driver no tenga. Requiere estudiar estabilidad del conjunto.

No comprar ni sustituir todavía. El UIM4247CM integra electrónica: no asumir que se puede conectar otro driver sin acceso a bobinas, compatibilidad del encoder y verificación del fabricante. El objetivo de centrado simple puede admitir una solución distinta del objetivo de force feedback reproducible.

Próximo paso: protocolo de banco con eje sin volante al comenzar, resguardo, corte accesible, límites conservadores e instrumental definido. Medir velocidad, seguimiento de rampas, torque, temperatura y fallos. La ausencia de curva impide prometer velocidad/aceleración con carga desde documentación solamente.

