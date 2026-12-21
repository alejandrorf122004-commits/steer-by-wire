# Protección de frenado del banco de feedback

Prediseño para un UIM4247CM con EG17-G50 y acople, sin volante ni carga externa. No se ha ensayado por encima de 900 rpm. No aplicar al NEMA 23 ni al volante montado.

## Energía de una parada

El [plano del motor, hoja 2](../manuals/compilacion-2026-12-15/UIROBOT/UIM4247CM_Plano_y_especificaciones.pdf) indica 75 g·cm², equivalentes a 7,5 × 10⁻⁶ kg·m². Se usa la unidad del plano. La [ficha de UIROBOT](https://www.uirobot.com/products/show-10.html) anuncia hasta 3.000 rpm, sin garantizar el par disponible a 24 V.

1. Velocidad angular del rotor ω = 2π × 3000/60 = 314,16 rad/s. La salida gira a 6,283 rad/s.
2. Energía cinética del rotor E = Jω²/2 = 0,37011 J.
3. Aproximación del [acople](../evidence/2026-12-21-eg17-g50.md) como cilindro macizo de acero de 25 × 75 mm, densidad supuesta 7.850 kg/m³. Masa 0,289 kg, J = mr²/2 = 2,26 × 10⁻⁵ kg·m². A 60 rpm aporta 0,000446 J. La pieza real es escalonada y hueca.
4. Total parcial 0,37056 J. Faltan inercias de engranajes y energía magnética. Las pérdidas reducen la fracción recuperada. Se estudia un escenario de 0,7411 J, el doble del parcial y sin descontar pérdidas. No es una cota certificada.

## Capacitancia para una sola parada

Por conservación de energía, C = 2E/(Vfinal² − Vinicial²). Con 24,2 V medidos en reposo y objetivo ilustrativo de 30 V se requieren 4.715 µF efectivos. Un condensador de 6.800 µF con tolerancia −20 % conserva 5.440 µF y daría 29,29 V en el modelo ideal. A 26,4 V iniciales se requerirían 7.300 µF efectivos. Verificar tolerancia, temperatura, ESR, corriente de rizado, precarga y descarga. El condensador no garantiza la disipación entre paradas. Véase [Texas Instruments](https://www.ti.com/lit/an/slvaft0/slvaft0.pdf).

## Rama activa propuesta

Fuente regulada única con limitación de corriente, fusible DC y corte de alimentación aguas arriba del módulo. Conservar el camino de disipación entre módulo y controlador al cortar la fuente. El corte no garantiza parada instantánea. Dimensionar cableado, protección y arranque con la corriente de entrada real y la curva de disparo. El manual UIM342 pide margen de alimentación de 1,5 veces. La corriente de fase no equivale a la del bus.

El [ODrive Regen Clamp](https://docs.odriverobotics.com/v/latest/hardware/regen-clamp-datasheet.html) bloquea retorno a la fuente y conmuta una resistencia externa. Entrada IN, salida OUT al UIM, resistencia exclusivamente entre R+ y R−. Tiene 800 µF típicos integrados. No se propone añadir automáticamente el banco de condensadores del cálculo anterior. La activación típica se produce 2,35 V por encima de la entrada. Con 24,2 V serían 26,55 V, sin garantía de limitar el pico a ese valor.

Para desaceleración lineal de 0,5 s, potencia mecánica inicial estimada 2E/t = 2,96 W en el escenario ampliado. En 0,05 s serían 29,6 W. Una resistencia candidata de 10 Ω disiparía al conducir 58,6 W a 24,2 V y 70,5 W a 26,55 V, con 2,66 A en este último caso. A 30 V serían 90 W. Elegir provisionalmente 100 W en chasis, montada según ficha térmica, con capacidad de pulso y potencia media verificadas. Potencia media = energía por parada × paradas por segundo. Evaluar también parada de emergencia y energía de fuentes externas. A 10 ms, el mismo modelo arroja 148 W iniciales y la resistencia por sí sola resulta insuficiente a 26,55 V. El PT1000 opcional puede desactivar la disipación por temperatura, por lo que hay que inhibir nuevas maniobras ante fallo térmico.

## Validación pendiente

Confirmar compatibilidad con UIROBOT, tensión admisible y demanda de entrada. Verificar con instrumentación de captura de transitorios en bornes del UIM, más medida de corriente y temperatura. Cablear con alimentación desconectada. Validar primero a baja velocidad, comprobar frenados repetidos y disparos antes de aumentar las rpm. Interrumpir ante alarmas, pérdida de seguimiento, sobretemperatura, caída fuera de rango o exceso del objetivo de tensión. Los dos adaptadores en serie siguen sin aprobación documentada para ese uso. El multímetro disponible no permite descartar picos cortos.

A 3.000 rpm de motor, las dos rampas de 0,5 s ocupan 180° de salida. Para 0,25 s de velocidad sostenida hacen falta 270° en total. Confirmar que el recorrido de banco esté libre. No usar este perfil con el volante limitado a ±90°.
