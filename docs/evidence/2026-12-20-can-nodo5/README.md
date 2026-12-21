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
