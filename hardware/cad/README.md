# Organizacion CAD

Esta carpeta contiene el diseno mecanico del sistema steer-by-wire.

## Estructura

- `vendor/`: modelos descargados de fabricantes o repositorios externos. No se
  modifican directamente.
- `parts/`: piezas disenadas para el proyecto, como soportes, ejes y carcazas.
- `assemblies/`: conjuntos que agrupan piezas propias y modelos de referencia.
- `drawings/`: planos acotados para fabricacion y documentacion.
- `exports/`: archivos derivados para impresion, corte o intercambio.

## Conjunto del volante

El conjunto principal se llama `steering-input-module` y puede contener:

- volante pequeno;
- eje;
- soporte del eje o rodamientos;
- portaiman;
- soporte del AS5600;
- tapa o proteccion;
- tornilleria y separadores.

## Convencion de nombres

Usar nombres estables y una revision al final:

```text
SBW-001_sensor-mount_v01
SBW-002_magnet-holder_v01
SBW-003_small-steering-wheel_v01
SBW-A01_steering-input-module_v01
```

El archivo nativo conserva la extension de la herramienta CAD. Los archivos
STEP, STL, DXF y PDF derivados se guardan en `exports/` o `drawings/`.

## Activos actuales

- `parts/SBW-001_as5600-sensor-mount_v01.SLDPRT`
- `parts/SBW-001_support-motor_v01.SLDPRT`
- `parts/SBW-002_bearing-mount_v01.SLDPRT`
- `parts/SBW-003_magnet-holder_v01.SLDPRT`
- `assemblies/steering-input-module/SBW-A01_steering-input-module_v01.SLDASM`
- `assemblies/support-motor-steering-box/support_v01.SLDASM`
- `vendor/stepper/EG17-G50.SLDPRT`

El soporte de motor `v01` ya incluye un estudio estatico preliminar exportado
por SolidWorks Simulation en la misma carpeta de `parts/`.

## Regla importante

Los archivos de `vendor/` son referencias geometricas. Si es necesario
corregirlos, se crea una copia en `parts/` con un nombre nuevo y se documenta
el cambio. Esto conserva el modelo original para comparar dimensiones.

## Atribución pendiente de incorporación v2

El volante mostrado por el usuario en 3DEXPERIENCE con nombre «Manubrio 2»
fue diseñado por Laura Daniela, estudiante de Ingeniería Mecatrónica.
Apellidos pendientes de confirmar. El CAD todavía no se ha recibido ni incorporado.
Al incorporarlo, documentar esta autoría junto al conjunto, su procedencia y revisión;
distinguir las adaptaciones posteriores del diseño original. Conservar las
atribuciones existentes de modelos de fabricantes y otros recursos externos.

- [Volante v2: diseño de Laura Daniela](assemblies/steering-wheel-v2/README.md). 3DXML recibido; STEP y revisión geométrica pendientes.
