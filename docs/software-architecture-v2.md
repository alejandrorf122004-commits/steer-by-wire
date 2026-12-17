# Arquitectura de software v2

Estado: borrador inicial, sin tecnología ni diseño de despliegue aprobados
Inicio: 2026-12-15

## Decisión de alcance

La implementación de software v2 empieza desde cero. El código v1 no se portará ni servirá de plantilla. La v1 se conserva como registro histórico para consultar comportamiento observado, configuración y lecciones. La inspección de la Raspberry Pi permitió documentar el sistema y prevenir arranques automáticos de motores. Tres servicios de movimiento de v1 quedaron deshabilitados el 17 de diciembre. El código de v1 se conserva como antecedente histórico y no forma parte de la implementación v2.

## Propósito

Desarrollar en banco un sistema de dirección por cable que mida el volante, controle el actuador de dirección y genere feedback activo. Más adelante se evaluará el modo simulador. No se considera validado para instalarse en el vehículo.

## Límites del sistema por aclarar

| Elemento | Estado conocido | Por definir |
|---|---|---|
| Raspberry Pi Zero 2 W | Raspbian 12, acceso SSH verificado; servicios de movimiento de v1 deshabilitados | Interfaces físicas disponibles y papel dentro de límites de seguridad |
| HAT RS485 CAN Rev2.1 con MCP2515 | Cristal marcado 12 MHz; `can0` observado a 500 kbit/s | Identificar transceptor, revisar terminación y aclarar reloj informado por el controlador |
| Actuador de dirección | UIROBOT UIM5756CM con EG23-G20-D8 20:1 | Identificar controlador/firmware y verificar límites por lectura |
| Motor de feedback UIM4247CM NEMA 17 | Disponible | Firmware/configuración observada, reductora instalada y capacidad de feedback que se pueda demostrar |
| Sensor de volante AMT212F-V | En tránsito desde casillero de Doral | Recepción, montaje, interfaz RS-485 y tasa de lectura verificada |
| Encoder del motor | Integrado en UIM | Lectura independiente accesible y relación temporal con la medida del volante |
| Parada/inhibición | Aún no caracterizada | Medio físico, comportamiento sin alimentación y mecanismo independiente de software |

## Funciones del sistema

Se definirán requisitos verificables para adquisición de posición, control de dirección, feedback, supervisión, selección explícita de modo, calibración, registro y diagnóstico. Valores de frecuencia, latencia, torque, velocidad, límites de recorrido y reacción a fallos permanecen abiertos hasta medición y justificación.

## Bloques lógicos candidatos

1. Adaptadores de sensores y actuadores, con unidades, tiempo, origen y validez explícitos.
2. Estado estimado del volante y de la dirección, con calidad y antigüedad de cada medida.
3. Control de dirección.
4. Control de feedback.
5. Supervisor de estados, permisos e inhibición.
6. Gestión de modos de banco, simulador y vehículo.
7. Registro de eventos, mediciones, órdenes y parámetros.
8. Calibración y diagnóstico.

La lista identifica responsabilidades. No define todavía procesos, hilos, lenguaje, framework, topología de mensajes ni tasas de ejecución. La Pi no se tratará como controlador de seguridad independiente.

## Primer trabajo de diseño

1. Identificar conectores, niveles eléctricos, protocolos y alimentación de cada componente.
2. Definir estados del sistema y transiciones permitidas, incluyendo inicio, calibración, habilitación, operación, fallo e inhibición.
3. Especificar el contrato de cada señal: unidad, signo, rango, tiempo de captura, periodo esperado, timeout y validez.
4. Trazar requisitos con fallos, mitigaciones y pruebas de banco.
5. Elegir estructura de software y tecnologías según los contratos y restricciones medidos.
6. Implementar primero simuladores/mocks y pruebas de contratos cuando sean útiles, antes de habilitar potencia de motores.

## Decisiones abiertas

- Sistema operativo y distribución de responsabilidades entre Pi y drivers.
- Lenguaje, paquetes y herramienta de pruebas.
- Identificadores CAN, arbitraje y política para pérdida/recuperación de comunicación.
- Interfaces internas y sincronización entre CAN, RS-485 y registro.
- Mecanismo de inhibición y estado seguro verificable.
- Objetivos medibles de control y aceptación en banco.

## Registro de cambios

| Fecha | Cambio | Motivo |
|---|---|---|
| 2026-12-15 | Se establece implementación de software v2 desde cero, conservando v1 solo como referencia histórica/restauración | Decisión de diseño |

