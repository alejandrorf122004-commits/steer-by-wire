# Modelos CAD de componentes

Este índice identifica los modelos del paquete recibido, su procedencia y si se incorporaron al repositorio. Los STEP de fabricantes se conservaron localmente en `hardware/cad/local-originals/`, excluidos de Git, porque las fuentes consultadas no conceden un permiso claro de redistribución.

## CAD de fabricantes conservado localmente

| Componente | Archivo local | Fuente oficial | Distribución en el repositorio |
|---|---|---|---|
| UIROBOT UIM4247CM, motor de feedback | `UIROBOT/UIROBOT_UIM4247CM.STEP` | [STEP UIROBOT](https://www.uirobot.com/uploads/files/076f2d74d529bcfb6d450f771a58d635.STEP) | No se encontró licencia pública de redistribución para este archivo. |
| UIROBOT UIM5756CM, motor de dirección | `UIROBOT/UIROBOT_UIM5756CM.STEP` | [STEP UIROBOT](https://www.uirobot.com/uploads/files/238847f81693e0af3933168fd671cb4b.STEP) | No se encontró licencia pública de redistribución para este archivo. |
| STEPPERONLINE EG17-G50, reductora 50:1 | `STEPPERONLINE/EG17-G50.STEP` | [STEP EG17-G50](https://files.omc-stepperonline.com/EG17-G50.STEP) | Las [condiciones del sitio](https://www.omc-stepperonline.com/terms-of-service) restringen la reproducción de su contenido sin permiso escrito. |
| STEPPERONLINE EG23-G20-D8, reductora 20:1 | `STEPPERONLINE/EG23-G20-D8.STEP` | [STEP EG23-G20-D8](https://files.omc-stepperonline.com/EG23-G20-D8.STEP) | Las [condiciones del sitio](https://www.omc-stepperonline.com/terms-of-service) restringen la reproducción de su contenido sin permiso escrito. |
| Waveshare RS485 CAN HAT Rev2.1, SKU 14882 | `Waveshare/Waveshare_RS485_CAN_HAT_Rev2.1_WVS14882.stp` | [Wiki, sección 3D Drawing](https://www.waveshare.com/wiki/RS485_CAN_HAT#3D_Drawing) y [ZIP oficial](https://files.waveshare.com/upload/5/52/RS485_CAN_HAT_3D_Drawing.zip) | La fuente ofrece el dibujo para descarga, pero no se encontró licencia de redistribución. Waveshare indica en su [información de soporte](https://docs.waveshare.com/support) que sus diseños de producto no son de código abierto salvo que se indique expresamente. |

La revisión de Waveshare corresponde al RS485 CAN HAT Rev2.1 y no al HAT (B).

## Modelo de Raspberry Pi de un tercero

El archivo `Third-party/Raspberry_Pi_Zero_2_W_Gerry_Sweeney_REFERENCIA.step` proviene de la [biblioteca de Gerry Sweeney](https://gerrysweeney.com/tools/parts/raspberry-pi-controllers/rpi-zero-2-w/), no de Raspberry Pi. La página lleva aviso de derechos reservados y no presenta una licencia para redistribuir el STEP. Se conserva únicamente de forma local como referencia visual. No debe usarse como maestro de cotas ni atribuirse al fabricante de la placa.

## Plano oficial de Raspberry Pi publicado

Se incluye el [plano mecánico oficial RP-008358-DS-1](../../../docs/manuals/compilacion-2026-12-15/Raspberry_Pi/RP-008358-DS-1-raspberry-pi-zero-2-w-mechanical-drawing.pdf), descargado de [Raspberry Pi](https://pip-assets.raspberrypi.com/categories/584-raspberry-pi-zero-2-w/documents/RP-008358-DS-1-raspberry-pi-zero-2-w-mechanical-drawing.pdf). La [política de licencias de Raspberry Pi](https://www.raspberrypi.com/licensing/) permite copiar y distribuir sus archivos de diseño, incluidos los dibujos mecánicos salvo indicación contraria en el archivo. El PDF se conserva sin modificaciones y con atribución al fabricante.

## Fichas y planos de motores y reductoras

Los planos PDF oficiales de UIROBOT para UIM4247CM y UIM5756CM, y los de STEPPERONLINE para EG17-G50 y EG23-G20-D8, ya están en la [compilación documental del proyecto](../../../docs/manuals/compilacion-2026-12-15/INDICE_Steer_by_Wire_v2.md). Se verificó que las copias del paquete coinciden con las fichas ya archivadas, por lo que no se añadieron duplicados.

## Verificación y uso

Los 11 archivos del paquete coincidieron con su manifiesto SHA-256. Los seis STEP locales se copiaron sin alteraciones. Los modelos sirven como referencias de diseño, no prueban tolerancias, materiales, masa, inercia, ajuste o seguridad. Antes de dimensionar soportes, comprobar unidades, cotas de brida, centros de agujeros, salientes de eje, conectores y altura del apilado Pi + HAT contra los planos y el hardware real.

Los nombres geométricos dentro de los modelos no identifican por sí solos la variante eléctrica del controlador. El STEP del motor de dirección no confirma el sufijo exacto del módulo instalado.
