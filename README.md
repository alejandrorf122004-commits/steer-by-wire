# Steer-by-Wire v2

Desarrollo de un sistema de dirección por cable con medición absoluta del volante, actuador de dirección por CAN y estudio de feedback activo.

Estado al 15 de diciembre de 2026: identificación de hardware, definición de arquitectura y preparación del banco. Las pruebas físicas v2 siguen pendientes. El software comienza desde cero.

## Comenzar aquí

- [Estado, acuerdos y pendientes](docs/v2-base-desarrollo.md)
- [Arquitectura de software](docs/software-architecture-v2.md)
- [Plan de trabajo del 15 al 20 de diciembre](docs/plan-semanal-v2-2026-12-14.md)
- [Documentación técnica y evidencias](docs/README.md)
- [Diseño mecánico del volante](hardware/cad/assemblies/steering-wheel-v2/README.md)

## Hardware de la v2

| Función | Componente | Estado |
|---|---|---|
| Cómputo | Raspberry Pi Zero 2 W | Disponible; inspección del sistema pendiente |
| Comunicaciones | RS485 CAN HAT Rev2.1, cristal 12 MHz reportado | Disponible; configuración por verificar |
| Dirección | UIROBOT UIM5756CM y EG23-G20-D8, 20:1 | Disponible; controlador y firmware por identificar |
| Feedback experimental | UIROBOT UIM4247CM, controlador UIM342H02P | Disponible; transmisión y viabilidad de feedback por decidir |
| Reductora de feedback candidata | EG17-G50, 50:1 | Disponible; comparación con transmisión directa pendiente |
| Sensor principal | Same Sky AMT212F-V | En casillero; llegada al banco pendiente |

El modo torque firmado del UIM no está confirmado. Los perfiles suave, normal y deportivo son objetivos de desarrollo. No hay validación vehicular de esta versión.

## Organización

- `docs/` reúne exclusivamente el trabajo y las referencias técnicas de v2.
- `hardware/` contiene los activos mecánicos de v2.
- `archive/v1/` conserva la documentación, código, pruebas y hardware históricos de v1.

El diseño original del volante es de Laura Daniela, estudiante de Ingeniería Mecatrónica; apellidos pendientes. Las fuentes de fabricante conservan sus atribuciones.

## Próxima actividad

Revisar la Raspberry Pi con la potencia de motores desconectada, documentar servicios y configuración, y preparar el entorno nuevo.

## Historial

La [v1 archivada](archive/v1/README.md) conserva sus resultados y procedimientos originales. Su estado funcional y sus ensayos no se atribuyen a v2. La rama `main` permanece sin modificar durante esta reorganización.
