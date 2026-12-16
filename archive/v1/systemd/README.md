# Servicios de la Raspberry Pi

Estas unidades se conservan como registro de los ensayos de arranque. Antes de reutilizarlas, revisa las rutas y las referencias del montaje.

| Unidad | Qué ejecutaba | Archivo disponible |
| --- | --- | --- |
| `steer-gamesir.service` | Una variante anterior de dirección por mando | `tools/gamepad_blind.py` quedó en la Raspberry. En el repositorio está [la variante GameSir](../tools/gamepad_steer.py). |
| `miliracing-rt.service` | Un emisor de aceleración para el gatillo RT | La unidad referencia `tools/throttle_sender.py`. El repositorio conserva [el emisor manual](../tools/throttle_manual_sender.py). |
| `steer-home-on-boot.service` | La rutina de comprobación y centrado del motor | [Programa de centrado](../tools/home_motor_on_boot.py). Puede mover el eje al arrancar y requiere la calibración del montaje. |

En el montaje posterior, `miliracing-direccion.service` ejecutaba `tools/gamepad_steer.py` y `miliracing-rt-gamesir.service` ejecutaba el emisor manual. Los parámetros registrados de dirección están en las [notas de GameSir](../docs/funcionamiento-direccion-gamesir.md). La calibración se guarda en la Raspberry y depende de cómo quedó montado el motor.
