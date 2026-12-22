# Par de arranque en el eje del volante

Protocolo propuesto, sin mediciones. ¿Cuánto esfuerzo externo hace falta para iniciar el giro y cuánto cambia al variar MT[1]? Se estudia el conjunto UIM4247CM y EG17-G50 sin volante. El objetivo de 3 N·m es una referencia de diseño.

## Montaje

Fijar la base, el motor y un carro de avance por tornillo. Un brazo rígido equilibrado con cubo de apriete transmite el esfuerzo del carro a la salida. Colocar el brazo cerca del apoyo de salida, medir 150 mm entre eje y punto de aplicación y orientar la fuerza a 90° al inicio. Usar articulaciones que eviten carga lateral en el instrumento. Verificar la capacidad del cubo, soporte, eje y carro antes de aplicar carga. Resguardar la trayectoria, limitar el desplazamiento y disponer de corte independiente. No sujetar el brazo con la mano ni ordenar giros con el sistema de medida conectado.

Usar dinamómetro bidireccional calibrado de 100 N con registro de pico y resolución de 0,1 N o mejor. [Referencia de prestaciones](https://mark-10.com/products/force-gauges/series-5/). El fondo de escala no es una carga de ensayo. Para esta primera prueba limitar la fuerza a 20 N con protección mecánica independiente, considerando la tolerancia del limitador. Si no hay giro, informar el límite alcanzado. No forzar la reductora.

## Medición

1. Verificar cero y calibración. Colocar un indicador angular en la salida y una referencia fija. Sincronizar la lectura de fuerza con el ángulo. Separar el juego inicial del giro sostenido y registrar el criterio angular usado. El encoder del motor queda antes de la reducción.
2. Medir primero con alimentación desconectada. Aumentar la fuerza lentamente a ritmo reproducible. Registrar el pico inmediatamente anterior al giro sostenido. Descargar, volver al mismo punto y repetir tres veces por sentido.
3. Antes de energizar, validar resguardo, limitador y corte. Con el eje descargado y sin órdenes de giro, empezar en 0,5 A. Registrar MT[1], MT[2], corriente de reposo configurada, tiempo de espera fijo y temperatura. Repetir a 0,8 y 1,2 A solo si se mantiene margen. Interrumpir ante movimiento inesperado, bloqueo, alarma o deslizamiento. Descargar y deshabilitar antes de reajustar.
4. Calcular T = F × r × sen(ángulo). A 90°, T = F × 0,150. Registrar incertidumbre del instrumento, distancia, alineación y dispersión. Comparar media y rango por sentido y condición. Una diferencia respecto a la referencia pasiva incluye fricción y efectos mecánicos. No equivale a una medida aislada de par electromagnético.

| Configuración | Sentido | Espera (s) | Pico (N) | Radio (mm) | Ángulo fuerza-brazo (°) | Par (N·m) | Observaciones |
|---|---|---:|---:|---:|---:|---:|---|

Para caracterizar par durante el giro se requiere otro montaje con transductor de par rotativo y carga controlada.
