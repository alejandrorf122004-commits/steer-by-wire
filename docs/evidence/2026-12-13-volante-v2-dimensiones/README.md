# Dimensiones preliminares del volante v2

Fecha: 2026-12-13. Fuente: medición CAD compartida por Alejandro en SolidWorks.
Diseño del volante: Laura Daniela, Ingeniería Mecatrónica; apellidos pendientes.

- Usuario identifica la medida como ancho total en la parte más ancha y propone eje centrado.
- Captura: componente horizontal dX = 253.33 mm; dY = 0.31 mm. Son componentes de la medición entre los puntos seleccionados; no se verificó independientemente el máximo geométrico del ensamble.
- Semiancho horizontal: 126.665 mm = 0.126665 m. No equivale necesariamente al brazo efectivo de fuerza en el centro de agarre.
- STEP abierto en SolidWorks según captura del usuario. No implica verificación de referencias, sólidos, materiales o propiedades físicas.
- Pendiente: altura total, centro de rotación preciso y radio efectivo hasta zona central de cada agarre.
- No hay medición física ni masa/inercia verificadas todavía.

![Medición del ancho en SolidWorks](01-ancho-volante-solidworks.png)

## Relación para esfuerzo

T = F * brazo perpendicular. Para dos manos que aporten fuerzas tangenciales iguales a igual radio: T = 2*F_mano*r. Para una sola mano: T = F_mano*r. La fuerza cambia con el punto y dirección de aplicación; no usar el semiancho exterior como radio de agarre confirmado.

## Radio aproximado de agarre confirmado por el usuario

Alejandro confirma que la vertical de la captura pasa por el futuro eje y que el punto izquierdo corresponde aproximadamente al apoyo de la mano. Se adopta r ≈ 118.94 mm = 0.11894 m como radio preliminar para fuerzas tangenciales. Es una separación horizontal dX; no usar la diagonal 133.71 mm como radio. No es una medición física ni una posición exacta e invariable de contacto.

![Separación horizontal al agarre](02-radio-aproximado-agarre-solidworks.png)

Para torque total T y dos manos que contribuyan tangencialmente por igual a ese radio: F_por_mano = T/(2*r). Con una sola mano: F = T/r. Ejemplo ilustrativo, no objetivo aprobado: T=1 N·m implica aproximadamente 4.20 N por mano con dos manos, o 8.41 N con una.

Esta confirmación reemplaza el pendiente anterior de radio de agarre para cálculos preliminares. Altura, masa, inercia, materiales y eje mecánico definitivo siguen pendientes.
