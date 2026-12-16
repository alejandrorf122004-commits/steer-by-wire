# Funcionamiento de la dirección con GameSir

## Alcance

Este documento describe el modo de dirección que usa el joystick del mando GameSir para controlar el motor UIM342 por CAN. No describe la dirección por AS5600 ni el acelerador RT.

La configuración descrita corresponde al montaje registrado en la Raspberry Pi. La copia local de `tools/gamepad_steer.py` conserva una revisión anterior con respuesta lineal y un solo centro. La curva expo y los retornos separados están documentados aquí como referencia del montaje.

## Arquitectura

1. El GameSir entrega el eje horizontal del stick izquierdo por `/dev/input/js0` en la Raspberry Pi de dirección.
2. `tools/gamepad_steer.py` lee ese eje y convierte su posición en una consigna absoluta de pulsos.
3. La Raspberry envía la consigna por `can0` al UIM342, nodo CAN 5, usando el HAT CAN.
4. El motor ejecuta la consigna y el programa registra el eje leído, el objetivo, la posición medida y el error.

El servicio que mantiene este modo es `miliracing-direccion.service`. Está configurado para iniciar con el sistema y para volver a intentarlo si el proceso termina. El acelerador RT funciona en un servicio separado.

## Cómo interpreta el joystick

- Usa el eje horizontal 0 del stick izquierdo.
- Aplica una zona muerta de 3 500 unidades para ignorar pequeñas variaciones alrededor del reposo.
- La curva expo 1.8 reduce el movimiento pedido cerca del centro. Al llegar al extremo del stick conserva el 100 % del recorrido configurado.
- El suavizado EMA usa `alpha=0.40` para filtrar la consigna.
- El envío de objetivos tiene un máximo configurado de 40 Hz y requiere un cambio de al menos el umbral configurado.

Por el signo del eje y la configuración actual, el programa identifica el sentido izquierdo con la rama que apunta al límite izquierdo; el otro sentido apunta al límite derecho.

## Referencias y límites guardados

La configuración vive en `~/Documentos/steer-by-wire/.sbw_motor_limits.json` en la Raspberry Pi de dirección. Los valores absolutos confirmados son:

| Referencia | Pulsos absolutos |
|---|---:|
| Centro base | −40 000 |
| Límite izquierdo | −97 192 |
| Límite derecho | 13 152 |
| Retorno al soltar después de girar a la izquierda | −39 800 |
| Retorno al soltar después de girar a la derecha | −40 000 |

Los límites están guardados como posiciones absolutas del motor. El retorno depende del último lado hacia el que se movió el joystick. Si el stick queda dentro de la zona muerta, el programa usa el centro de retorno correspondiente a ese lado.

## Servicio y archivos principales

- `tools/gamepad_steer.py`: lectura del joystick, curva de sensibilidad, selección de destino, suavizado y envío de consignas.
- `tools/steer_by_wire_can_runtime.py`: comunicación CAN de bajo nivel con el UIM342.
- `.sbw_motor_limits.json`: centro, topes y centros de retorno laterales.
- `/etc/systemd/system/miliracing-direccion.service`: arranque automático y parámetros de ejecución.

Parámetros de dirección configurados en el servicio: nodo 5, rampas de aceleración y desaceleración de 150 ms, umbral de reenvío de 10 pulsos, `alpha=0.40` y `expo=1.8`. Este resumen no incluye la velocidad del motor.

## Comprobación sin mover el motor

En la Raspberry Pi de dirección:

```bash
systemctl status miliracing-direccion.service --no-pager
journalctl -u miliracing-direccion.service -n 30 --no-pager
cat ~/Documentos/steer-by-wire/.sbw_motor_limits.json
```

El registro debe mostrar el eje del mando, `target`, `motor`, `err`, `stopped` e `in_position`. Si `/dev/input/js0` no existe, el proceso de GameSir no puede leer el joystick y el servicio intentará reiniciarlo.

## Nota sobre seguridad y calibración

La curva expo cambia cómo se traduce el stick a recorrido; no cambia los pulsos guardados de centro ni los topes. Los centros de retorno laterales son referencias separadas del centro base. Verificar los valores y el movimiento en banco antes de usar el vehículo.
