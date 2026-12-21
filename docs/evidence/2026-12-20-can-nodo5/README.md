# Tiempo de respuesta del nodo 5 por CAN

20 de diciembre de 2026 · Raspberry Pi Zero 2 W · UIM4247CM · 500 kbit/s

Se consultó MS[1] con el motor en reposo, sin volante ni AMT. Se envió una consulta por vez desde Python con SocketCAN. El tiempo de ida y vuelta incluye la ejecución en Linux, desde antes del envío hasta la recepción. Se verificaron identificador, longitud, índice y velocidad cero. El ensayo se interrumpe ante una trama inesperada o tras 20 ms sin respuesta.

Cada plazo vence un periodo después del inicio programado de la consulta. Incluye la demora al despertar el proceso. Cuando la respuesta se retrasa, el siguiente periodo se reprograma desde la recepción. La frecuencia efectiva se estima con el tiempo del bloque más un periodo. P95 indica el tiempo dentro del cual llegó al menos el 95 % de las respuestas.

| Objetivo (Hz) | Efectiva (Hz) | Consultas | Mediana (ms) | P95 (ms) | Máximo (ms) | Fuera de plazo |
|---:|---:|---:|---:|---:|---:|---:|
|10|10|50|0,921|0,952|1,034|0|
|50|49,99|250|0,964|0,980|1,055|0|
|100|99,98|500|0,899|0,916|0,973|0|
|200|199,96|1000|0,873|0,897|2,134|0|
|400|399,90|2000|0,859|0,897|1,370|1|
|800|799,39|4000|0,855|0,917|2,687|7|
|1000|966,55|5000|0,860|0,970|1,784|2180|

El barrido duró unos cinco segundos por frecuencia. Las 12.800 consultas recibieron respuesta. A 1 kHz se incumplió el 43,6 % de los plazos aun con una mediana inferior a 1 ms.

## Comprobación sostenida a 200 Hz

En un minuto se recibieron las 12.000 respuestas a una frecuencia efectiva de 199,79 Hz. La mediana fue de 0,874 ms, el P95 de 0,914 ms y el máximo de 13,057 ms. Se incumplieron 18 plazos de 5 ms (0,15 %). Los contadores de la interfaz registraron 24.800 envíos y 24.800 recepciones entre ambas pruebas, sin errores ni descartes.

Se propone evaluar 100 Hz en una prueba prolongada y registrar por separado el retraso de inicio y el tiempo de respuesta. Queda pendiente definir la antigüedad admisible de cada lectura. Las mediciones corresponden a un solo nodo en reposo y no garantizan tiempos de control bajo carga.

## Validación a 100 Hz durante cinco minutos

Con un calendario fijo de 10 ms y el nodo 5 en reposo se recibieron 30.000 respuestas válidas, todas dentro del periodo previsto. Los contadores de CAN aumentaron en 30.000 tramas por sentido sin errores ni descartes.

| Tiempo en ms | Mediana | P95 | P99 | Máximo |
|---|---:|---:|---:|---:|
| Desde el instante previsto hasta iniciar el envío | 0,0920 | 0,1085 | 0,1221 | 3,1508 |
| Desde el envío hasta recibir la respuesta | 0,8835 | 0,9765 | 1,0304 | 6,0750 |
| Total por consulta | 0,9763 | 1,0848 | 1,1481 | 6,1785 |

El reloj monotónico de la Pi mide el retraso de inicio del proceso, que incluye Python y la planificación de Linux. La segunda medición también incluye tiempo del sistema operativo. El total se calculó por muestra. La menor holgura observada fue de 3,82 ms.

Se adopta 100 Hz como referencia provisional de lectura en reposo. Antes de fijar la frecuencia del control se repetirá la medición con movimiento y después con tráfico de los demás dispositivos. El plazo de 10 ms corresponde al periodo elegido para este ensayo. La tolerancia del sistema ante datos atrasados sigue pendiente.

Registro original en la Pi, hz100.csv. SHA-256 `c7e6f21d97696cc4403fd9a73909c2e005536d17a93da97d2cafbbc2c2a1b2d2`.

## Preparación del ensayo en movimiento

Se suspendió el arranque antes de habilitar la etapa de potencia. Tras configurar PR y luego SP, DV[3] confirmó +160.000 cuentas y DV[2] confirmó 4.800 cuentas/s. Sin embargo, DV[0] devolvió 0 y MS[0] indicó modo 0 (JOG). El manual UIM342 V6.05 describe la selección de PTP con PR y asigna 1 a PTP. Falta determinar cuándo se actualiza el modo en esta variante con MO=0.

En el primer intento, el lector recibió el acuse de ST mientras esperaba el de MO. Se confirmó por consulta separada MO=0. Última posición 120.170, velocidad cero. No se envió BG. Las consignas quedaron preparadas y deben revisarse antes de arrancar. No hay muestras dinámicas de este intento.

## Ensayo dinámico a 100 Hz

DV[0] permaneció en 0 al habilitar y cargar PR y SP. En una prueba corta de 320 cuentas a 320 cuentas/s, interrumpida con ST, DV[0] y MS[0] indicaron PTP al consultar después de BG. Se comprobó PTP tras BG también en ambos tramos del ensayo. La lectura previa al inicio resultó insuficiente para identificar el modo que se ejecutaría.

Se ordenaron +160.000 y −160.000 cuentas a 4.800 cuentas/s sin carga, con calendario fijo de 10 ms por tramo. La posición pasó de 120.177 a 280.178 y regresó a 120.178. Tras confirmar MO=0 se leyeron 120.177 cuentas y velocidad cero.

De 6.868 consultas respondidas, 6.866 indicaron velocidad distinta de cero. El tiempo total mediano fue 0,9902 ms, P99 de 1,0581 ms y máximo de 49,9456 ms. El máximo de ida y vuelta fue 2,2839 ms. La interfaz no registró errores ni descartes.

Cinco consultas consecutivas del regreso (índices 2709 a 2713) excedieron 10 ms. La primera empezó 48,9765 ms tarde y recibió respuesta en 0,9691 ms. Las siguientes recuperaron el calendario en ráfaga. El registro localiza la demora antes del envío, sin identificar su causa.

No se cumplió el criterio de responder siempre dentro de 10 ms. Para aislar el efecto del registro conviene repetir con muestras en memoria, escribir al finalizar y medir los intervalos entre respuestas. Queda pendiente definir la reacción ante datos vencidos antes del control activo.

Archivo en la Pi run100.csv, SHA-256 `e8970b7729a1b122d832cff784701aef4a09e3c000423a676db504cc879859b2`.

## Repetición con registro en RAM

Se mantuvieron los dos tramos de ±160.000 cuentas a 4.800 cuentas/s y el periodo de 10 ms. Las muestras se acumularon en memoria y se escribió el CSV después de deshabilitar el controlador. El nodo pasó de 120.177 a 280.177 cuentas y volvió a 120.176. Se confirmó MO=0 y velocidad cero. La interfaz no registró errores ni descartes.

| Registro | Consultas tardías | Mediana (ms) | P99 (ms) | Máximo total (ms) | Mayor intervalo entre respuestas (ms) |
|---|---:|---:|---:|---:|---:|
| CSV durante el giro | 5 de 6.868 | 0,990 | 1,058 | 49,946 | 58,755 |
| RAM | 0 de 6.868 | 0,975 | 1,169 | 8,222 | 17,254 |

El plazo se mide desde el instante programado hasta recibir la respuesta. El intervalo se calcula entre recepciones sucesivas dentro de cada tramo. Con RAM, el retraso máximo de inicio fue de 7,192 ms y la ida y vuelta alcanzó 2,635 ms. Cada consulta cumplió su plazo, aunque en un intervalo transcurrieron 17,254 ms sin una lectura nueva.

Un ciclo por método no permite atribuir la pausa anterior a la escritura. Conviene alternar ambos métodos en varios ciclos y evaluar la antigüedad admisible de la posición antes de usarla para control.

Archivo en la Pi ram100.csv, SHA-256 `7b9334c3be83ca548ccd47683e0a68ae7441a1aeb2d0effcbf72498597d9e2fb`.

## Seis ciclos alternados a 100 Hz

Cada ciclo incluyó una vuelta de ida y otra de regreso a 4.800 cuentas/s con el nodo 5 sin carga. Se alternó la escritura de filas CSV durante el movimiento con la acumulación en RAM y escritura al final de cada ciclo. El sistema operativo puede diferir la escritura física del archivo.

| Ciclo | Método | Muestras | Fuera de 10 ms | Máximo total (ms) | Mayor intervalo entre respuestas del mismo tramo (ms) |
|---:|---|---:|---:|---:|---:|
|1|CSV|6869|0|5,430|14,418|
|2|RAM|6869|0|8,008|17,005|
|3|CSV|6869|0|5,298|14,300|
|4|RAM|6869|0|1,902|10,554|
|5|CSV|6869|0|2,004|10,532|
|6|RAM|6869|0|6,077|15,085|

Los seis registros terminaron en 120.176 cuentas con velocidad cero. Al recuperar los archivos de la carpeta alternado en la Pi, can0 estaba inactiva. No se recuperó el acuse final de deshabilitación.

Las 41.214 muestras cumplieron el plazo individual. La pausa anterior no se reprodujo, por lo que no se puede atribuir al CSV. Se propone conservar 100 Hz para lectura en banco y usar una cola acotada en RAM con escritura independiente para evitar que el registro bloquee la adquisición. Antes del control activo habrá que validar la antigüedad máxima tolerable, la reacción ante datos vencidos y el comportamiento con el resto del sistema conectado.

## Segunda serie alternada, 21 de diciembre de 2026

Dos intentos se interrumpieron antes de la serie completa. En el primero, DV[0] todavía indicaba 0 al consultar inmediatamente después de BG. Se dejó una espera de 5 ms antes de verificar el modo. En el segundo, con CSV, la consulta 1825 comenzó 1.001,417 ms tarde y la respuesta tardó 0,975 ms. Entre las dos lecturas la posición avanzó 4.855 cuentas. El programa paró al recuperar la ejecución. El umbral de 50 ms no garantiza una parada en ese tiempo si el lector se bloquea.

Se añadió un segundo proceso en la misma Pi para solicitar parada y deshabilitación ante ausencia de respuestas durante el giro. Comparte sistema operativo y bus con el lector. Su actuación ante fallos queda por validar. La serie comenzó desde la nueva posición de 210.194 cuentas, con una vuelta de ida y otra de regreso a 4.800 cuentas/s por ciclo y consultas a 100 Hz.

| Ciclo | Registro | Muestras | Tardías | Máximo total (ms) | Mayor intervalo (ms) |
|---|---|---:|---:|---:|---:|
|1|CSV|6868|0|7,052|11,673|
|2|RAM|6868|0|7,802|16,833|
|3|CSV|6868|0|7,021|10,469|
|4|RAM|6868|0|6,898|10,642|
|5|CSV|6868|0|7,028|10,204|
|6|RAM|6868|0|7,025|11,095|

Los seis retornos fueron de 210.194 cuentas. Al deshabilitar se confirmó MO=0, velocidad cero y 210.195 cuentas. Registros en la Pi bajo serie2.jsXpGe/serie_final y serie2.jsXpGe/repeticion para el intento parcial.

Se mantienen 100 Hz como objetivo de adquisición en banco. La serie completa no demuestra una ventaja de RAM ni identifica la causa de la pausa. Se propone separar el registro del lector mediante una cola acotada, marcar muestras con reloj monotónico y comprobar en simulación la detección de datos vencidos y la inhibición de nuevas órdenes antes del feedback activo.
