# Solucion AS5600 aplicada - 2026-10-13

**Actualizacion posterior:** la captura de movimiento lento descrita al final
confirmo que el seguimiento aun falla. La validacion anterior demostro mejores
tiempos de envio, pero no garantiza fluidez ni correcta velocidad de seguimiento.

## Cambios

El usuario confirmo que GPIO25, pin fisico 22, solo esta conectado al HAT CAN.
Se elimino `GPIO.setup(22, GPIO.OUT, initial=GPIO.LOW)` del programa
`/home/cnvte11/Documentos/completofinal/completo.py`, preservando sus demas bytes
y su codificacion. Copia original: `completo.py.pre_gpio25_20261013`.
Se pauso el seguimiento, se restauro GPIO25 como entrada y se reinicio CAN.
`pinctrl get 25` confirmo entrada en nivel alto. No hubo mensajes del kernel
desde 12:09:30 (hora de la RPi) durante la consulta posterior.

En `tools/as5600_steer_hold.py`:

- La velocidad SP se configura una vez al iniciar.
- Cada objetivo PA conserva su confirmacion CAN y un reintento ante timeout.
- BG se envia con CW 0x16, la modalidad sin ACK de aplicacion documentada en
  `docs/manuals/UIM342_V6.05.pdf`, pagina 56. Esto evita bloquear el bucle por
  las confirmaciones BG ausentes que producian esperas de 350 ms.
- Se consultan estado y posicion. Si el motor queda detenido lejos del objetivo
  y la orden tiene al menos 0.2 s, se recupera el movimiento. Tres recuperaciones
  sin progreso o 1 s sin progreso lejos del objetivo provocan parada controlada.
- Los errores de envio CAN y las consultas de estado fallidas se propagan;
  las comprobaciones de alarma del motor siguen activas.

La espera de instrucciones con ACK conserva 0.35 s. Un ensayo de 50 ms con BG
que requeria ACK provoco una parada y se descarto. La solucion definitiva usa
el modo BG sin ACK documentado y verifica el movimiento real posteriormente.
El programa del mando no recibio cambios de control.

## Captura De Un Minuto

Motor: 60000 pps; rampas 100 ms; comandos hasta 40 Hz; telemetria a 5 Hz.

| Medicion | Sensor inicial | Sensor corregido |
| --- | ---: | ---: |
| Envios registrados | 847 | 576 |
| Tiempo medio de envio | 17.245 ms | 1.175 ms |
| Tiempo maximo de envio | 368.055 ms | 2.406 ms |
| Envios mayores de 100 ms | 29 | 0 |
| Mayor hueco del bucle | 2495.773 ms | 8.400 ms |
| P95 del intervalo entre reportes | 512.970 ms | 202.767 ms |
| Reportes de estado | 231 | 299 |

No hubo CAN_RETRY, errores I2C ni fallos terminales en la captura descargada.
Hubo una recuperacion automatica a los 16.31 s: el motor estaba a 1284 pulsos
del objetivo; en el siguiente reporte, a los 16.51 s, el error era cero.
La prueba de movimiento alcanzo aproximadamente -0.76 a +0.77 del recorrido.
Los movimientos humanos no fueron identicos a la captura inicial; el numero
de comandos no debe interpretarse como una medida aislada de fluidez fisica.
Se verifico la eliminacion de los bloqueos largos en ese ensayo; falta la
apreciacion del operador sobre la sensacion final y la prueba de todo el recorrido.

## Archivos Y Estado

- Captura RPi: `/home/cnvte11/Documentos/steer-by-wire/logs/as5600_noack_validation_20261013.log`
- Captura PC: `C:/Users/Admin/AppData/Local/Temp/as5600_noack_validation_20261013.log`
- Copia del sensor anterior: `tools/as5600_steer_hold.pre_speed_cache_20261013.py`
- Parche GPIO: `docs/diagnostics/reserve_gpio25_for_can.patch`

Se comprobaron orden PA/BG, recuperacion de PA y propagacion de errores con un
motor simulado. El modulo compilo en PC y RPi; la tabla corresponde a movimiento
real en banco. La red volvio a 192.168.144.x y la IP actual al terminar era
192.168.144.83. El seguimiento se deja continuo con los mismos parametros de
motor y filtros, sin `--timing`, con telemetria normal a 10 Hz.

## Fallo Posterior En Movimiento Lento

El usuario reporto fallos al girar despacio. Se capturaron 90 segundos del
registro del programa ya activo, sin reiniciarlo ni cambiar parametros.
Hubo 890 muestras de movimiento, angulos de -100.83 a +88.77 grados y un error
maximo de 43157 pulsos. No aparecieron mensajes CAN_RETRY, I2C_ERROR, FALLO ni
Traceback durante esa captura.

313 muestras tuvieron error mayor de 1000 pulsos y velocidad de 300 pps o menos.
El tramo continuo mas largo tuvo 83 muestras, aproximadamente 8.3 s a 10 Hz.
Se observaron mesetas a 192, 264 y 288 pps mientras el objetivo seguia cambiando,
a pesar de que la configuracion solicitada era 60000 pps. Al cambiar el patron
de objetivos, el motor volvio a velocidades cercanas a 60000 pps y alcanzo
objetivos. El patron confirma un seguimiento deficiente, no solo una bandera
stopped incoherente.

La recuperacion introducida actua sobre stopped=True; estas mesetas reportan
stopped=False y desplazamiento real. Por ello no activa una recuperacion ni la
parada por ausencia de progreso. No se debe confundir progreso minimo con un
seguimiento correcto.

Hipotesis a contrastar: actualizaciones PTP pequenas pueden mantener al driver
en un perfil lento. Ademas, el sensor configura SP una vez, mientras el mando
que funciona bien repite PA/SP/BG para cada objetivo. Esta es una diferencia
introducida en la optimizacion y debe probarse antes de atribuir toda la causa
al sensor fisico. La primera correccion a evaluar es restaurar SP para cada
objetivo del sensor, conservando GPIO25 corregido y el modo BG sin ACK.
La causa exacta requiere esa prueba; esta captura no demuestra por si sola
que reiniciar rampas o conservar SP sea la unica causa.

Captura: `/home/cnvte11/Documentos/steer-by-wire/logs/as5600_slow_capture_20261013.log`.
Copia PC: `C:/Users/Admin/AppData/Local/Temp/as5600_slow_capture_20261013.log`.
