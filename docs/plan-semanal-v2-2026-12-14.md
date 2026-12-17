# Hoja de ruta v2

Actualizada el 17 de diciembre de 2026. Las tareas aparecen en el orden de sus dependencias. Las fechas se asignarán cuando se conozca la disponibilidad de banco y del AMT.

## Completado

- Inventario fotográfico de motores, reductoras, HAT y fuentes.
- Inspección remota de la Raspberry Pi Zero 2 W. Sistema Raspbian 12.
- Deshabilitación de los servicios de v1 que podían enviar comandos de dirección, acelerador o centrado al arrancar.
- Revisión de configuración CAN. `can0` está configurada a 500 kbit/s y permitió intercambio CAN con el UIM4247CM. Queda por aclarar el reloj reportado por el controlador MCP2515.
- Identificación CAN del UIM4247CM como nodo 5 y lectura de estado/posición en ese nodo. Evidencia en `docs/evidence/2026-12-17-uim4247cm-referencia-can/`.
- Comparación de lectura realizada: el UIM4247CM respondió en el nodo 5 y el UIM5756CM no respondió a las consultas realizadas en ese nodo. La falta de respuesta no confirma por sí sola una avería.
- Confirmación de que el desarrollo de software de v2 empieza desde cero. El código de v1 no será base de implementación.

## Pendiente, en orden

| Orden | Actividad | Resultado que permitirá avanzar |
|---|---|---|
| 1 | Con la alimentación apagada, verificar en el UIM5756CM el pinout y continuidad de CAN-H/CAN-L, la referencia común, alimentación del módulo de control, terminación del bus y dirección CAN configurada. Repetir consulta de lectura tras cada corrección, manteniendo la Pi/HAT y 500 kbit/s. | Identificar o descartar fallas de conexión/configuración antes de evaluar o reemplazar el controlador. |
| 2 | Resolver la configuración física y lógica CAN del HAT. Confirmar transceptor, cristal, terminación, parámetros del overlay, velocidad y estado de `can0`. Investigar por qué `ip -details link` muestra 6 MHz mientras el cristal está marcado 12.000 MHz. | Configuración de comunicaciones explicada y prueba de lectura repetible con un nodo a la vez. |
| 3 | Completar la preparación del banco. Registrar fuente y polaridad, medición de tensión/corriente, sujeción, protección del eje y corte local. Las dos fuentes en serie ya se usaron con un motor a la vez y sin carga; repetir esa condición con instrumentos y guardar resultados. | Montaje inicial documentado y límites de ensayo definidos a partir del manual y la medición. |
| 4 | Caracterizar por separado el NEMA23 con EG23-G20-D8, inicialmente desacoplado de la caja de dirección. Confirmar lectura de posición/velocidad, respuesta a parada, deshabilitación y pérdida de comunicación, con límites previamente definidos. | Comportamiento básico y estado tras parada conocidos antes de acoplarlo a la dirección. |
| 5 | Caracterizar el NEMA17 de feedback con transmisión directa y luego con EG17-G50, si el montaje permite una comparación controlada. Medir fricción, retorno al mover externamente, velocidad y esfuerzo con instrumento. | Evidencia para decidir si el conjunto UIM puede generar feedback útil y qué transmisión conviene. |
| 6 | Cuando el AMT212F-V llegue al banco, documentar referencia exacta, cable y montaje. Probar primero lectura RS-485 sin motores activos. Verificar trama, paridad, signo, cero, demora y muestras perdidas. | Lectura angular del sensor principal verificada de forma independiente. |
| 7 | Definir requisitos funcionales, estados, transiciones, datos e interfaces de software. Incluir señal, unidad, signo, antigüedad, validez, timeout, error y respuesta. Construir la matriz de fallos y criterios de aceptación. | Especificación de arquitectura v2 trazable, revisada antes de elegir estructura de módulos o tecnologías. |
| 8 | Implementar desde cero las interfaces y pruebas de software v2. Empezar con pruebas de contratos y simulación de entradas/salidas; luego integrar lecturas reales y habilitación controlada. | Primera versión ejecutable con comportamiento comprobable y registro de eventos. |
| 9 | Integrar el NEMA23 con la caja de dirección y el sensor principal. Probar con recorrido reducido y carga de banco conocida. | Seguimiento, límites y respuesta ante fallos verificados en banco. |
| 10 | Solo después de validar por separado dirección y feedback, integrar ambos lazos y probar modos banco/simulador. La instalación en el vehículo queda para una etapa posterior, prevista cuando se recupere acceso al carro. | Pruebas de integración con límites y resultados trazables. |
## Condiciones de avance

- Mantener deshabilitados los servicios de control de v1 durante la caracterización.
- No reutilizar código, protocolos de aplicación ni estructura de software de v1. La referencia histórica sirve para localizar riesgos y comparar resultados, y cada decisión de v2 se implementa y verifica de nuevo.
- Comenzar con un motor y un nodo CAN a la vez. No asumir identificadores únicos hasta leerlos.
- Separar consigna, respuesta del controlador y medición independiente.
- Antes de cada movimiento, escribir límites numéricos de corriente, velocidad, aceleración, recorrido y duración basados en el modelo exacto, firmware, carga y soporte disponibles.
- Usar un corte de potencia accesible y mantener el eje protegido y sujeto. No empezar sujetando el volante con las manos.
- No declarar seguridad de una función basándose solo en la Pi, una parada por software o la respuesta documentada de una variante diferente.

## Evidencia de cada ensayo

Guardar en `docs/evidence/AAAA-MM-DD-nombre-de-prueba/` el procedimiento, hardware y firmware, configuración, alimentación, carga y transmisión, límites previos, registros brutos, resultado y cualquier incidencia. Un ensayo se marca como completado al contar con evidencia de su resultado.

## Dependencias que no bloquean el inicio

La llegada del AMT es necesaria para validar la medición principal, pero no impide identificar los UIM ni revisar CAN. La selección final del feedback puede esperar a las mediciones del NEMA17. La masa e inercia del volante y la curva torque-velocidad son necesarias para cerrar el dimensionamiento dinámico, pero no para inspeccionar la Pi ni realizar lecturas de identificación.
