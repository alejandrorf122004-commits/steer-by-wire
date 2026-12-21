# Repetibilidad del motor de feedback a 4.800 cuentas/s

**Fecha:** 20 de diciembre de 2026  
**Motor/controlador:** UIROBOT UIM4247CM / UIM342H02P, nodo CAN 5  
**Transmisión:** STEPPERONLINE EG17-G50, relación nominal 50:1  
**Banco:** Raspberry Pi Zero 2 W, RS485/CAN HAT, CAN a 500 kbit/s  
**Montaje:** sin volante ni sensor AMT instalado, sin carga externa en el eje de salida

## Objetivo y perfil

Evaluar la repetibilidad de posición reportada por el controlador en tres ciclos de una vuelta de salida en cada sentido. La velocidad se triplicó respecto a la prueba anterior, de 1.600 a **4.800 cuentas/s**.

Con la configuración declarada de 3.200 cuentas por vuelta del motor y reductora 50:1, cada vuelta de salida corresponde a 160.000 cuentas. La velocidad ordenada equivale nominalmente a 90 rpm en el motor o 1,8 rpm en la salida. Se mantuvo aceleración y desaceleración de 1.000 en AC y DC. La [verificación posterior](2026-12-21-eg17-g50.md) indica rampas de 1.000 ms con IC[4]=1.

Antes de mover, se verificó que el driver estuviera deshabilitado, la corriente de trabajo en 1,6 A y el límite de velocidad LM[0] en 160.000 cuentas/s. El perfil se mantuvo bajo ese límite. El controlador confirmó los ajustes y cada orden de movimiento.

## Lecturas observadas

La posición inicial fue **120.169 cuentas**. Se alternaron seis movimientos relativos de +160.000 y −160.000 cuentas.

| Ciclo | Extremo positivo | Retorno al punto inicial | Error de retorno |
| ---: | ---: | ---: | ---: |
| 1 | 280.170 | 120.169 | 0 cuentas |
| 2 | 280.170 | 120.169 | 0 cuentas |
| 3 | 280.170 | 120.169 | 0 cuentas |

Cada tramo positivo midió +160.001 cuentas y cada retorno midió −160.001 cuentas. La lectura final después de deshabilitar el controlador fue **120.170 cuentas**, una cuenta por encima del punto inicial. El eje quedó detenido y el driver deshabilitado.

## Resultado

La posición reportada por CAN repitió los mismos extremos en los tres ciclos a 4.800 cuentas/s. La diferencia final de una cuenta equivale aproximadamente a 0,00063 % de una vuelta de salida, usando 160.000 cuentas/vuelta como escala nominal.

## Alcance

Esta prueba caracteriza la repetibilidad de la lectura del controlador durante movimientos posicionales sin carga. No valida la alineación visual de marcas, precisión angular absoluta, comportamiento con volante, respuesta del AMT212F-V, torque, esfuerzo de retorno ni estabilidad de un lazo de feedback. El controlador se mantuvo en control de posición, no en control de torque.

## Evidencia

Se observaron acuses CAN para los cambios de posición, inicio, lectura de velocidad/posición y deshabilitación. La velocidad reportada llegó a cero en cada extremo. El driver se dejó deshabilitado tras la lectura final.

El punto mecánico de referencia todavía no está calibrado a grados. Cuando se instalen el sensor AMT y el volante, se deberá repetir la comparación entre ambas mediciones y definir criterios de aceptación adecuados para el conjunto montado.

