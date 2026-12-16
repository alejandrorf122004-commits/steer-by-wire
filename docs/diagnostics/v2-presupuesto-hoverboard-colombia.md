# Presupuesto preliminar: hoverboard + Flipsky + encoder

Consulta: 2026-12-13. Valores publicados, sin checkout ni compras. No confirman compatibilidad final o disponibilidad en destino.

## Opciones encontradas en Colombia

- Bigtrónica, Medellín: motor recuperado usado/probado, referencia MOT-2817, 36V, 350W máximo anunciado, tres fases y sensores Hall. Precio publicado COP60000, impuestos incluidos. Estado publicado: FUERA DE STOCK. Tamaños variables; confirmar diámetro, mecánica y estado. https://bigtronica.com/aeromodelismo-hobbies/motores-drones/motor-brushless-con-rueda-de-goma-hoverboard-5053212028176.html
- Mercado Libre Colombia: L-faster 6.5 pulgadas 350W, anuncio con referencia 36V y 800rpm nominales. Precio y disponibilidad no verificables con el acceso disponible; no se incluye en suma. No equivale a inventario local confirmado. https://www.mercadolibre.com.co/lfaster-rueda-motor-65--auto-equilibrio-goma-350w/up/MCOU4111649084
- Alternativa de donante completo Simaro: hoverboard publicado COP1036000, en existencias según página. Se descarta como primera opción económica para recuperar un solo motor. https://simaro.co/scooter-hoverboard-con-bluetooth-ruedas-luminosas-color-negro

No se encontró una oferta verificable de motor suelto local disponible con precio menor que la referencia agotada. No se contactó a vendedores.

## Subtotal de componentes

| Componente | Precio base | Estado |
|---|---|---|
| Motor Bigtrónica | COP60000 | Agotado; referencia de presupuesto, no compra disponible |
| Flipsky Mini FSESC4.20 | USD56 = COP196395.92 | Envío e importación sin cotizar |
| Same Sky AMT102-V | COP122891.72 | Precio unitario mostrado en página Mouser Colombia; inventario y entrega por confirmar |
| Total base | COP379287.64, aproximadamente COP380000 | NO es total puesto en marcha |

Conversión de referencia: COP3507.07/USD para fecha de corte, consultada en https://dolar.wilkinsonpc.com.co/2026-12-13 . No es tasa de tarjeta ni cotización aduanera.

Flipsky: https://flipsky.net/collections/electronic-products/products/mini-fsesc4-20-50a-base-on-vesc%C2%AE-4-12-with-aluminum-anodized-heat-sink
Encoder: https://co.mouser.com/en/ProductDetail/Same-Sky/AMT102-V?qs=WyjlAZoYn533PQfgnorrMg%3D%3D

## Partidas no cotizadas

Reservas internas orientativas, no precios encontrados: envío/importación COP80000–180000; adaptación mecánica COP80000–180000; cableado/conectores/protecciones COP50000–100000. Componentes más reservas: aproximadamente COP590000–840000. Estos rangos pueden quedar cortos y no sustituyen cotizaciones.

FUERA de ese rango: fuente adecuada o reutilización verificada de fuente existente; circuito de gestión de energía regenerada; posibles modificaciones de filtros/shunts y trabajo de calibración; electrónica HID para simulador si se elige. No se puede cerrar costo de todo el sistema hasta definir estas partidas y destino de envío.

## Compatibilidad pendiente

AMT102-V es candidato ABZ, distinto de AMT212F-V RS-485. Confirmar niveles lógicos y adaptación a revisión exacta del FSESC. Su eje admisible 2–8mm no garantiza montaje directo sobre eje de hoverboard: en estos motores eje y estator suelen fijarse y carcasa/rotor gira. Diseñar captura de rotación real del rotor, sin asumir encoder sobre parte inmóvil. La adaptación y soporte pueden dominar costo.

No usar Hall incluido como garantía de suavidad háptica. Selección condicionada a verificación eléctrica y ensayo de torque estático, reversión y temperatura. USD56 de controlador no representa costo total de feedback.
