# NEMA 17 · Parámetros de banco del 20 de diciembre de 2026

Se consultó el UIM4247CM en el nodo 5 a 500 kbit/s con la Pi Zero 2 W. Se activó can0 temporalmente. Los cinco servicios de v1 revisados estaban inactivos. Se limitaron las consultas a lectura, sin habilitar el motor ni escribir parámetros. No se midieron tensión, corriente ni desplazamiento físico.

[Captura de las tres series](can.txt) · 19 solicitudes y 19 respuestas, sin errores ni descartes. La identificación ML coincide con la [referencia anterior](../2026-12-17-uim4247cm-referencia-can/README.md). Las tres consultas MO devolvieron 0.

| Registro | Lectura |
|---|---|
| IC[0,1,6,7] | Arranque automático desactivado, positivo antihorario, lazo cerrado configurado y límite por software desactivado |
| MT[0,1,2,3] | 16 micropasos, 2,0 A de trabajo configurados, reposo al 50 %, retardo de 10 ms para habilitación automática |
| QE[0,1,4] | 4096 líneas/vuelta, umbral de error de 160 pulsos, 3200 cuentas escaladas/vuelta del motor |
| MS[0] | Posición relativa 0 |
| MS[1] | Velocidad 0 y posición −39 816 en tres muestras |

Interpretación según el [manual V6.05](../../manuals/UIM342_V6.05.pdf), §§3.5, 6.2, 6.7, 6.9, 6.10 y 6.25. La escala coincide con 200 × 16. Si MS[1] sigue el eje con MO apagado, el cambio angular esperado es Δcuentas × 0,1125° en el motor. Con reducción ideal 50:1 se divide entre 50. Falta comprobar seguimiento, signo, holgura y cero físico.

Antes de habilitar la potencia se debe aclarar la diferencia entre el ajuste de 2,0 A y los 1,7 A de placa y verificar cómo se especifican ambas corrientes. El ajuste no demuestra control de par bidireccional.

## Próximo ensayo

Confirmar si está instalada la EG17-G50. Evitar forzar su salida. Con eje directo, referencia angular externa y potencia inhibida, contrastar 90° con 800 cuentas en magnitud y verificar el retorno al origen. Registrar desviación y repetibilidad. Si cambia MO o se pierde comunicación, suspender el ensayo.

## Primera observación con la EG17-G50 instalada

Se pudo girar a mano el acople de unos 20 mm de diámetro con moderada facilidad. El esfuerzo se valoró de forma cualitativa. Tras la manipulación se consultó el nodo 5 sin ordenar movimiento.

```text
(1797811692.343337) can0 04280095#
(1797811692.343600) can0 05080015#00
(1797811692.554384) can0 04280091#01
(1797811692.554757) can0 05080011#010000008C47FFFF
(1797811692.765244) can0 04280095#
(1797811692.765563) can0 05080015#00
```

MO indicó 0 a ambos lados de la consulta. MS[1] pasó de −39 816 a −47 220 cuentas entre series. La diferencia de −7404 cuentas equivale en teoría a −16,66° en la salida. Sin referencia externa ni captura durante el giro, queda pendiente confirmar la escala y el sentido. Se conserva la reductora para la siguiente comparación.

## Referencia visual del acople tras reconectar la alimentación

Se tomó como cero provisional la posición marcada del acople respecto de la carcasa, pendiente de confirmar la alineación visual. En la [captura inicial](marca-inicial.txt) se recibieron 11 respuestas a 11 consultas. MO indicó 0 al inicio y al final, IC[0] indicó 0 y QE[4] indicó 3200. Las cinco lecturas MS[1] coincidieron en −47 220 cuentas y velocidad cero. MS[0] indicó −7404 cuentas relativas. No se modificó el origen del controlador.

La coincidencia con la última lectura anterior al encendido no demuestra que se registren giros sin alimentación. La siguiente comprobación separará ese caso del seguimiento con la electrónica alimentada.

## Lectura después del giro manual sin alimentación

Con todo desconectado se giró manualmente el acople hacia la derecha mirando desde el extremo del eje. Luego se reconectaron alimentación y CAN. La lectura se tomó sin moverlo, con las manos retiradas.

[Captura de tramas](giro-manual-con-alimentacion.txt). El controlador volvió a contestar en el nodo 5. MO indicó 0 antes y después. Cuatro lecturas MS[1] consecutivas indicaron velocidad 0 y posición absoluta −39 816. MS[0] indicó posición relativa −7404.

La lectura absoluta previa, con marcas alineadas antes de desconectar, era −47 220. El cambio observado es +7404 cuentas. Usando 3200 cuentas por vuelta del motor y la reductora 50:1, eso equivale teóricamente a +16,66° en la salida. Un giro de 90° requeriría aproximadamente 40 000 cuentas.

La lectura demuestra que el controlador reporta una diferencia de posición tras la manipulación sin alimentación. No valida todavía que el acople se haya desplazado exactamente 90°. El ángulo se estimó visualmente y no se verificó contra las marcas con instrumento. También quedan por confirmar experimentalmente la escala y el signo en la salida de la reductora. No se modifica el cero configurado del controlador.

## Estabilidad de la segunda lectura con el driver deshabilitado

Tras los ensayos de corriente, se consultó MS[1] a 100 Hz durante 10 s. Las 1.000 respuestas indicaron 211.220 cuentas y velocidad cero, todas dentro de su periodo de 10 ms. MO=0 antes y después, IC[0]=0 y QE[4]=3.200. Sin comandos de giro ni cambios de configuración. Traza en la Pi, reposo-6mg6gilc.csv.

Una posición constante también es compatible con un registro congelado. Para comprobar seguimiento externo, mantener la electrónica alimentada y disponer de un montaje protegido con inhibición independiente de movimiento. Con referencia angular de salida, registrar tres ciclos desde un cero local hasta +9°, centro, −9° y centro. Se esperan 4.000 cuentas en magnitud por lado con EG17-G50. Medir signo, error de retorno y respuesta a la inversión. No usar la posición de esta sesión como cero absoluto. La evaluación de redundancia requiere comparar con el AMT y estudiar fallos comunes, pérdida de referencia y desacople mecánico.

### Cero visual confirmado

Con EG17-G50 instalada y las marcas del acople y la carcasa alineadas según observación del operador, MO=0 y tres consultas consecutivas MS[1] devolvieron 01 00 00 00 13 39 03 00. Se adoptan 211.219 cuentas como cero local exclusivamente para esta sesión. Se conserva el origen interno. No se ha comprobado aún el seguimiento externo.

### Ventana de movimiento externo de 10 s

En externo-t6c3eq5l.csv, entre los índices 5000 y 6000 (50,001 a 60,001 s), MO=0 en ambos extremos. MS[1] pasó de 211.187 a 208.773 cuentas con mínimo de 173.954. Respecto al cero visual de 211.219, la excursión negativa equivale nominalmente a 83,85°. Falta contraste angular externo. La captura continua se interrumpió tras el índice 6140 por tiempo de espera agotado. CAN quedó en ERROR-WARNING, causa sin determinar.

### Revisión de la captura completa

El operador realizó varios recorridos libres. Las 6.141 muestras disponibles hasta 61,40 s muestran una inversión superior a 900 cuentas (2,025°). La posición bajó hasta 173.954 (−83,85° a 55,09 s) y subió hasta 231.127 (+44,79° a 61,14 s). La captura terminó antes de confirmar otra inversión. Los ángulos son estimaciones por relación nominal. Aunque cambió la posición, la velocidad de MS[1] permaneció en cero en todas las muestras. Para evaluar el amortiguamiento se deberá contrastar la velocidad calculada por diferencias de posición y tiempo con una referencia externa. Queda pendiente aclarar el corte CAN y repetir recorridos de amplitud conocida.

### Diagnóstico posterior al corte

El operador indicó que no desconectó el banco. CAN seguía en ERROR-WARNING, con una transición a advertencia, una a estado pasivo y cero bus-off. Después de 100 consultas volvió a ERROR-ACTIVE sin reinicio. En una captura posterior de 10 s a 100 Hz se obtuvieron 1.000 posiciones iguales a 210.210 con MO=0 en los controles y sin aumento de esos contadores. Se desconoce la causa. Antes de interpretar otro recorrido hay que contrastar las marcas con el cero anterior (211.219).

### Nueva referencia tras perder la marca

Se adoptaron 210.210 cuentas como 0° local de la siguiente prueba (tres lecturas idénticas, MO=0). El eje no se accionó y se conservó el origen interno. La nueva referencia está 1.009 cuentas por debajo de la anterior. Ángulo nominal en grados = (lectura − 210.210) × 360 / 160.000. Pendiente rehacer la marca y verificar la lectura al reconectar.

### Segundo corte durante la captura externa

Cero confirmado tras rehacer las marcas. En tmpi829l7eh.csv se guardaron 755 muestras idénticas (210.210 cuentas, velocidad cero) hasta 7,541 s. La consulta programada para 7,55 s agotó la espera de 20 ms. MO=0 en los controles previos. CAN pasó de ERROR-ACTIVE a ERROR-WARNING. Los contadores de advertencia y estado pasivo aumentaron de 1 a 2 cada uno, sin bus-off. No se observó desplazamiento antes del corte. Falta contrastar con el instante del primer giro físico y revisar alimentación y enlace CAN.

El operador confirmó que movió la palanca. No se conoce el instante exacto del giro respecto a la última muestra. En la comprobación posterior persistía ERROR-WARNING y una consulta MS[1] agotó el tiempo de espera. No se pudo verificar la posición final ni atribuir el fallo al movimiento.

Antes de comparar con el driver activo, can0 indicó ERROR-PASSIVE (contador de estado pasivo en 3). La consulta MO sin datos agotó el plazo de respuesta. No se envió habilitación. Queda pendiente verificar alimentación y señalización del controlador con el eje quieto.

El operador observó el LED verde, sin distinguir el patrón de brillo. Tras reiniciar únicamente can0 a 500 kbit/s, la interfaz volvió a ERROR-ACTIVE y el nodo respondió MO=0. Esta recuperación no identifica la causa del corte ni acredita estabilidad.

### Recuperación y diagnóstico

Tras recuperar can0 se consultó ER[0] (00 00 00 00 00 00) y MS[0] (00 38 01 00 00 00 00 00), sin error reportado en ese momento. No se borraron registros. El [manual UIM342](../../manuals/UIM342_V6.05.pdf) distingue borrar información de errores (ER[0]=0), limpiar indicadores (MS[0]=0) y resolver un atasco (§3.7). Ninguna de esas acciones restablece el bus de la Pi. En [SocketCAN](https://docs.kernel.org/networking/can.html) restart-ms automatiza la recuperación de BUS-OFF. No se observó BUS-OFF en estos cortes. Para el banco se propone registrar el estado antes de recuperar la interfaz y verificar nodo y posición sin reanudar movimiento automáticamente.

### Velocidad media estimada en giro externo

En externo-t6c3eq5l.csv la diferencia de posición multiplicada por 360/160.000 y dividida entre los tiempos de recepción da −16,46 °/s entre índices 5000 y 5509 y +21,26 °/s entre 5509 y 6114. El campo de velocidad de MS[1] permaneció en cero. Son medias de salida nominales, incluidas las pausas. El manual §3.8 llama al campo SP velocidad actual sin precisar que proceda del encoder. Los ensayos con MO=1 y movimiento ordenado no aíslan el efecto de habilitar. Para distinguirlo se necesita giro externo instrumentado y protegido con MO=1 sin consigna de giro.

### Comprobación del cableado durante 30 segundos

Tras reiniciar can0 se recuperaron 200 lecturas estables. En la ventana posterior de 30 segundos a 100 Hz se recibieron 3.000 respuestas de posición entre 210.210 y 210.212 cuentas. MO=0 al inicio y en los controles de cada segundo. La interfaz permaneció en ERROR-ACTIVE en ambas comprobaciones, con contadores de advertencia, pasivo y bus-off sin cambios (3, 4, 0). Traza cable-fm3gduwq.csv. No se reprodujo el corte. Pendiente confirmar qué tramos del cable se manipularon durante la captura.
