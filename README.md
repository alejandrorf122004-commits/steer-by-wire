# Steer-by-Wire v2

La segunda versión del proyecto desarrolla una dirección por cable con medición absoluta del volante, un actuador por CAN y feedback activo en evaluación.

Estado al 17 de diciembre de 2026: hardware identificado y revisión inicial de la Pi completada. La caracterización física de v2 sigue pendiente. El software se desarrollará desde cero.

## Comenzar aquí

- [Estado, acuerdos y pendientes](docs/v2-base-desarrollo.md)
- [Arquitectura de software](docs/software-architecture-v2.md)
- [Plan de trabajo del 15 al 20 de diciembre](docs/plan-semanal-v2-2026-12-14.md)
- [Documentación técnica y evidencias](docs/README.md)
- [Diseño mecánico del volante](hardware/cad/assemblies/steering-wheel-v2/README.md)

## Hardware de la v2

| Función | Componente | Estado |
|---|---|---|
| Cómputo | Raspberry Pi Zero 2 W | Raspbian 12; servicios de movimiento v1 deshabilitados |
| Comunicaciones | RS485 CAN HAT Rev2.1, cristal marcado 12 MHz | CAN a 500 kbit/s; reloj MCP2515 por aclarar |
| Dirección | UIROBOT UIM5756CM y EG23-G20-D8, 20:1 | Disponible; controlador y firmware por identificar |
| Feedback experimental | UIROBOT UIM4247CM, controlador UIM342H02P | Disponible; transmisión y viabilidad de feedback por decidir |
| Reductora de feedback candidata | EG17-G50, 50:1 | Disponible; comparación con transmisión directa pendiente |
| Sensor principal | Same Sky AMT212F-V | En camino desde el casillero; recepción y prueba pendientes |

El modo torque firmado del UIM no está confirmado. Los perfiles suave, normal y deportivo son objetivos de desarrollo. No hay validación vehicular de esta versión.

## Organización

- `docs/` reúne exclusivamente el trabajo y las referencias técnicas de v2.
- `hardware/` contiene los activos mecánicos de v2.
- `archive/v1/` conserva la documentación, código, pruebas y hardware históricos de v1.

El diseño original del volante es de Laura Daniela, estudiante de Ingeniería Mecatrónica; apellidos pendientes. Las fuentes de fabricante conservan sus atribuciones.

## Próxima actividad

Identificar los controladores y firmware de los motores, manteniendo deshabilitados los servicios de movimiento de v1.

## Historial

La [v1 archivada](archive/v1/README.md) conserva sus resultados y procedimientos originales. Se consulta como antecedente para riesgos y comparación. La implementación de software v2 se diseña y construye desde cero.

