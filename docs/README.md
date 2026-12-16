# Documentacion del proyecto

Este indice agrupa la documentacion del repositorio para que el portfolio se
lea rapido y sin perder el hilo tecnico.

## Empezar aqui

1. [README principal](../README.md)
2. [Evaluacion de hardware](hardware-evaluation.md)
3. [Arquitectura del enlace actual](arquitectura-uim2513-rs232-can.md)
4. [Manual del AS5600 con Raspberry Pi Zero 2 W](manual-as5600-rpi-zero-2w.md)
5. [Roadmap](roadmap.md)
6. [Evaluacion del HAT MCP2515 RS485/CAN](hat-wvs-14882-evaluacion.md)
7. [Manuales del proyecto](manuals/README.md)
8. [Seguimiento directo AS5600-CAN-UIM342](direct-can-follow-runtime.md)
9. [Dirección con GameSir y referencias de calibración](funcionamiento-direccion-gamesir.md)

## Bitácora de pruebas

- [Comparación entre AS5600 y GameSir](diagnostics/as5600_vs_mando_2026-10-13.md)
- [Ajustes del AS5600 y observaciones al girar despacio](diagnostics/as5600_solucion_validada_2026-10-13.md)
- [Lectura y recuperación de alarmas del UIM342](borrar-error-can-direccion.md)
- [Servicios de la Raspberry Pi](../systemd/README.md)

## Archivos de apoyo

- [oled-compass-display.md](oled-compass-display.md) explica la flecha en la OLED
- [hat-can-probe.md](hat-can-probe.md) primer paso para validar el HAT WVS-14882
- [evidencia 2026-08-05](evidence/2026-08-05/README.md) video y resultados del seguimiento completo
- [evidencia 2026-08-17](evidence/2026-08-17/README.md) soporte motor-caja de direccion v01

## Recomendacion de uso

- Usa `README.md` para entender el proyecto en 1 minuto.
- Usa `docs/hardware-evaluation.md` para decidir si el HAT RS485/CAN vale la pena.
- Usa `docs/repo-assets.md` para saber que fotos o videos faltan para dejar el
  GitHub listo como portfolio.

## Desarrollo v2

- [Base, alcance y pendientes](v2-base-desarrollo.md)
- [Arquitectura de software v2, borrador desde cero](software-architecture-v2.md)
- [Hardware de feedback y cálculos iniciales](diagnostics/v2-feedback-hardware-2026-12-13.md)

- [Evaluación Flipsky Mini FSESC4.20 para feedback](diagnostics/v2-flipsky-mini-fsesc420-evaluacion.md).

- [Presupuesto preliminar hoverboard en Colombia](diagnostics/v2-presupuesto-hoverboard-colombia.md).

- [Plan de trabajo v2: 15–20 diciembre de 2026](plan-semanal-v2-2026-12-14.md). Actualizado tras recibir motores; fechas objetivo y pruebas condicionadas a preparación del banco.
