# Hoja de ruta v2: 15 al 20 de diciembre de 2026

Actualizada el martes 15. Sustituye el calendario propuesto el 13; no atribuye actividades al lunes 14 sin evidencia. Fechas objetivo propuestas, ajustables según preparación del banco.

## Estado confirmado

Alejandro ya tiene dos motores, caja de dirección y Raspberry Pi. Referencia del motor nuevo, su driver y reductora siguen sin documentarse. No están confirmados disponibilidad de fuente/HAT/cables/instrumental, acceso a Pi ni llegada del AMT212F-V. No se ha ejecutado ninguna prueba física v2 en este chat. Se pospone compra de feedback hasta caracterizar lo existente.

## Objetivo semanal

Iniciar la arquitectura de software v2 desde cero, inventariar la plataforma física y dejar preparado un banco reproducible. La comunicación y lectura de cada motor, y los primeros movimientos limitados, quedan como objetivos condicionales de la semana si se conocen las referencias y se cumplen las condiciones de ensayo. Mantener explicación de teoría y arquitectura junto a cada práctica.

| Fecha objetivo | Trabajo | Resultado verificable |
|---|---|---|
| Martes 15 | Iniciar especificación de arquitectura v2 desde cero; inventario físico con fotos e identificación de motor nuevo, driver, reductoras, caja de dirección, Pi/HAT y fuentes | Documento de arquitectura en borrador y ficha de componentes/conexiones con referencias legibles |
| Miércoles 16 | Encender solo Pi con potencia de motores desconectada; inspeccionar servicios y autoarranque para impedir interferencia de v1; respaldar configuración v1 solo como referencia/restauración; acordar límites del software nuevo | Inventario de instalación y respaldo recuperable, sin código v1 seleccionado para portado; límites y responsabilidades v2 documentados |
| Jueves 17 | Con energización controlada: identificación y parámetros de un motor a la vez, sin órdenes de movimiento; comparar manual con firmware; comprobar lecturas del NEMA17 | Nodo, firmware, unidades, corriente, micropasos, rampas, límites y registro de encoder |
| Viernes 18 | Ensayo de movimientos pequeños de cada motor por separado y paradas ST/MO; dirección inicialmente desacoplada de caja cuando sea viable | Datos con marcas de tiempo, signos y conversiones confirmados; parámetros y video de cada prueba |
| Sábado 19 | Si pasos previos pasan, integrar NEMA23/caja de dirección con montaje verificado; caracterizar seguimiento y fricción. Preparar esfuerzo NEMA17, sin exigir ensayo si falta instrumental | Comparación orden/movimiento y observaciones mecánicas; evidencia o bloqueo explícito |
| Domingo 20 | Revisar resultados, actualizar arquitectura y decidir siguientes ensayos de feedback | Tabla de capacidades verificadas/pendientes, conclusiones y siguiente semana. Reporte dashboard solo al solicitarlo |

## Condiciones para avanzar

- Inventario y conexión: fotografiar equipos desenergizados y comprobar alimentación específica de cada modelo. No extrapolar valores de otro motor ni de familia UIM.
- Pi y respaldo: antes de conectar potencia, controlar procesos que puedan enviar órdenes. Respaldar configuración real; conservar copia con acceso restringido si contiene datos privados y guardar al repo solo archivos depurados.
- Inicio limpio de software: los servicios existentes se inspeccionan para evitar activación accidental y facilitar restauración. No se inicia ningún motor desde el software v1 ni se usa su código como esqueleto de v2. La arquitectura nueva define contratos y pruebas antes de la implementación.
- CAN: comenzar con un motor por vez; no asumir nodos distintos. Revisar terminación, bitrate e identificadores antes de compartir bus.
- Potencia: revisar autoenable del driver; sujetar/resguardar mecanismo, disponer de corte local y definir recorrido admisible. No asumir que enviar MO=0 después de encender evita movimiento inicial.
- Lecturas: diferenciar consigna de posición real; verificar sentido, escala y respuesta al desplazamiento externo con driver deshabilitado cuando la mecánica lo permita, sin forzar reductora.
- Movimiento: registrar previamente límites numéricos de velocidad, aceleración, corriente, recorrido y duración, escogidos con manual/firmware/modelo y montaje real. No buscar máximos ni reutilizar parámetros v1 a ciegas.
- Integración: comprobar caja, acoples, soportes, holgura y topes antes de acoplar; empezar con recorrido interior conservador, sin buscar topes a golpes.
- Esfuerzo: requiere brazo medido, dinamómetro/balanza adecuados y soporte. Las manos no son instrumento para calibrar torque; no sujetar volante activo como primera prueba.

Si faltan condiciones, desplazar actividad conservando secuencia. No comprar nuevo driver, abrir electrónica UIM ni modificar shunts durante esta etapa.

## Primera entrega del usuario

1. Foto general de ambos motores, caja y Pi/HAT, sin energizar.
2. Fotos legibles de etiquetas del motor nuevo, driver y reductoras; NEMA17 ya identificado como UIM4247CM y EG17-G50 en conversación.
3. Etiqueta de fuente(s), cables disponibles y confirmación de multímetro/sujeción/corte.
4. Confirmar si llegó AMT212F-V. Su ausencia no impide comenzar caracterización de actuadores.

## Evidencia por ensayo

Carpeta docs/evidence/AAAA-MM-DD-nombre-de-prueba/. Guardar procedimiento, configuración, versión de software, alimentación, carga/transmisión, criterios previos, datos brutos, observaciones y fotos/video. Un ensayo planeado no se marca completado hasta tener resultado.

## Aprendizaje asociado

Inventario: límites e interfaces. Respaldo: reproducibilidad y despliegue. Lectura CAN: protocolo y semántica. Movimientos: perfiles y lazos internos. Integración: relación de transmisión y carga. Cierre: decisiones basadas en evidencia, útiles para tesis y entrevistas.
