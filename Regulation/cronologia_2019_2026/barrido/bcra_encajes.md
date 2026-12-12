# Cronología de Efectivo Mínimo (BCRA) relevante para FCI money market, PSP, cauciones y plazos fijos, 2019-2026

Barrido realizado el 5-dic-2026.

## Nota de método (leer antes de usar)

- `curl` hacia bcra.gob.ar, boletinoficial.gob.ar, vlex y archive.org fue **bloqueado por el proxy de egreso** de la sesión (HTTP 403). No se pudo descargar ningún PDF ni correr `pdftotext`.
- Los textos primarios se leyeron con **WebFetch sobre las URL oficiales del BCRA** (`/Pdfs/comytexord/A####.pdf`, `/archivos/Pdfs/...` y el texto ordenado `t-efemin.pdf`). WebFetch devuelve una extracción hecha por un modelo intermedio, con citas textuales parciales (fragmentos de hasta 125 caracteres) y no el PDF completo. "VERIFICADO" en esta tabla significa: **se leyó el texto primario del BCRA por esta vía**; las cifras citadas deberían cotejarse contra el PDF antes de citarlas en el paper, sobre todo las que el extractor reportó como cifras sin rótulo.
- El cupo de WebFetch de la sesión se agotó (100 por hora) antes de cerrar todas las normas; las pendientes están en la sección 3.
- Nombre correcto del texto ordenado: **`t-efemin.pdf`** (no `t-efecmin.pdf`, que da error). Versión leída: "Texto ordenado al 29/05/26", **última comunicación incorporada: A 8443**. Lectura hecha el 5-dic-2026: no hay modificaciones de Efectivo Mínimo posteriores a mayo-2026 incorporadas.
- Columnas de alícuotas: "Grupo A" = entidades del Grupo A y sucursales o subsidiarias de G-SIB no incluidas en él; "Resto" = restantes entidades.
- **Considerandos**: ninguna de las 28 comunicaciones leídas trae considerandos ni fundamentos. Todas son circulares que transcriben "en su parte pertinente" la resolución del Directorio. Los fundamentos solo aparecen, si acaso, en comunicados de prensa o en el Informe de Política Monetaria (fuente distinta).

### Numeración de los puntos (cambia a lo largo del período)

| Concepto | Numeración histórica | Numeración vigente (TO 29/05/26) |
|---|---|---|
| Depósitos a la vista que constituyen el haber de FCI MM | "1.3.X" (A 6992), luego 1.3.13 (2021 a oct-2024) | **1.3.12** (desde A 8124, nov-2024) |
| Cauciones bursátiles tomadoras / pases pasivos en pesos | 1.3.18 (A 8000, may-2024) | **1.3.13** (1.3.13.1 pesos, 1.3.13.2 ME) |
| Fondos de clientes de PSPOCP en cuentas de depósito | 1.3.14 (A 7429) | **1.3.14** |
| Plazo fijo en pesos por plazo residual | 1.3.5.1 | 1.3.5.1 |
| UVA/UVI | 1.3.9 o 1.3.10 según la versión | 1.3.9 |
| Integración con BONTE (Bonos del Tesoro en pesos) | 1.3.14 (2019), 1.3.15 (2022), 1.3.17 (A 7611), 1.3.16 | **1.3.16** |
| Integración con LELIQ, NOBAC y títulos públicos por suscripción primaria | 1.3.15 (2019), 1.3.16 o 1.3.18 (2022) | **1.3.17** |

## 1. Tabla cronológica (ordenada por fecha de vigencia)

| # | Norma | Emisión | Vigencia | Instrumento / punto | Antes | Después | Forma de integración | Considerandos | Fuente primaria | Estado |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | A 6616 | 20-12-2018 | 1-1-2019 (Resto); 1-2-2019 (Grupo A). Exigencia diaria (2.3): 1-1-2019 | Reemplaza todo el punto 1.3. Vista (1.3.1, 1.3.2.1, 1.3.3); plazo fijo pesos 1.3.5.1 | n/d en el texto | Vista 45 / 20. PF pesos (Grupo A / Resto): hasta 29 d 35/14; 30-59 d 25/10; 60-89 d 7/5; 90 d o más 0/0. FCI MM no tiene ítem propio (cae en vista). | Grupo A: LELIQ/NOBAC hasta 13 pp de PF hasta 29 d y UVA; hasta 10 pp de vista y PF 30-59 d. BONTE nov-2020: hasta 5 pp (2 pp en tramo iii). Exigencia diaria ME 50% si hubo deficiencia el mes anterior. | No | https://www.bcra.gob.ar/Pdfs/comytexord/A6616.pdf | VERIFICADO |
| 2 | A 6706 | 30-5-2019 | 1-6-2019 | 1.3.7.1 (judiciales), 1.3.13 (reducción por localidades categoría II a VI: -2 pp vista, -1 pp plazo), 1.3.14 (deducciones), 1.3.15 (LELIQ) | n/d | Judiciales pesos 32/25/7/0 (Grupo A) y 13/10/5/0 (Resto). Reducción geográfica. | Grupo A: LELIQ/NOBAC hasta 13 pp (PF hasta 29 d y UVA) y 10 pp (vista, PF 30-59 d, judiciales i-ii) | No | https://www.bcra.gob.ar/Pdfs/comytexord/A6706.pdf | VERIFICADO |
| 3 | A 6728 | 1-7-2019 | 1-7-2019 | 1.3.5.1 tramos i a iii, 1.3.7.1 i a iii, 1.3.9 (UVA) | PF Grupo A 35/25/7; Resto 14/10/5 | **-3 pp** a todas las entidades: PF Grupo A 32/22/4/0; Resto 11/7/2/0 (cifras posteriores confirmadas en el anexo de A 7573) | Opción de integrar julio y diciembre de manera conjunta (posición bimestral) | No | https://www.bcra.gob.ar/Pdfs/comytexord/A6728.pdf | VERIFICADO |
| 4 | A 6885 | 30-1-2020 | 31-1-2020 (registro de PSPOCP desde 1-3-2020) | **No modifica Efectivo Mínimo.** Aprueba las normas "Proveedores de servicios de pago que ofrecen cuentas de pago" | n/a | Exige que el 100% de los fondos de clientes del PSP esté en cuentas a la vista en pesos en entidades financieras del país; a pedido expreso del cliente pueden invertirse en FCI de mercado de dinero. | n/a (regla de custodia, no de encaje) | No | https://www.bcra.gob.ar/Pdfs/comytexord/A6885.pdf | VERIFICADO |
| 5 | A 6978 | 16-4-2020 | 17-4-2020 | Operaciones de caución bursátil de entidades financieras (no es un punto de Efectivo Mínimo) | Permitidas | Las entidades financieras no pueden realizar cauciones bursátiles tomadoras ni colocadoras | n/a | No | https://www.bcra.gob.ar/Pdfs/comytexord/A6978.pdf | VERIFICADO |
| 6 | A 6992 | 23-4-2020 | **24-4-2020** | Crea el ítem "Depósitos en pesos a la vista que constituyan el haber de FCI de mercado de dinero" en 1.3 | Vista general (45 Grupo A / 20 Resto) | **0 / 0** | n/a | No | https://www.bcra.gob.ar/Pdfs/comytexord/A6992.pdf | VERIFICADO (el "antes" es INFERIDO: antes no había ítem propio) |
| 7 | A 7429 | 30-12-2021 | **1-1-2022** | Nuevo 1.3.14: saldos en pesos de cuentas de PSPOCP donde se depositan fondos de clientes | Vista general (45 / 20), INFERIDO | **100 / 100** | Sin títulos al inicio. El mismo anexo confirma FCI MM (entonces 1.3.13) en 0%. | No | https://www.bcra.gob.ar/Pdfs/comytexord/A7429.pdf | VERIFICADO |
| 8 | A 7536 | 30-6-2022 | **1-10-2022** | Reemplaza 1.3 y 1.5 (franquicias); deroga 6.3 | PF Grupo A 32/22/4/0 | PF Grupo A **25/14/4/0**; Resto 11/7/2/0. UVA 7/5/3/0. Vista 45/20 sin cambio. | Vista: Grupo A hasta 4 pp con LELIQ/NOBAC/títulos; Resto hasta 10 pp. PF de titulares privados y SPNF: toda la exigencia integrable (salvo la porción BONTE). BONTE 23-5-2027 hasta 5 pp. | No | https://www.bcra.gob.ar/Pdfs/comytexord/A7536.pdf | VERIFICADO |
| 9 | A 7573 (hojas por A 7556 pto. 4) | 5-8-2022 | 27-7-2022 | Nuevo 1.3.15 cuentas especiales agro (pesos) | n/a | 0 / 0. Anexo confirma FCI MM 0/0 y PSP 100/100 | Plazo mínimo de 90 días para títulos de suscripción primaria desde 13-7-2022 | No | https://www.bcra.gob.ar/Pdfs/comytexord/A7573.pdf | VERIFICADO |
| 10 | A 7611 | 22-9-2022 | **22-9-2022** | 1.3.14 PSP (integración, punto 1.3.17 de entonces) | 100% en efectivo | 100%, de los cuales **hasta 45 pp integrables con "Bonos del Tesoro Nacional en pesos vencimiento 23 de mayo de 2027"** (TY27P) | Títulos valuados a mercado, en Subcuenta 60 de CRyL; quedan comprendidos en el punto 9.2 (financiamiento al SPNF) | No | https://www.bcra.gob.ar/Pdfs/comytexord/A7611.pdf | VERIFICADO |
| 11 | A 7988 | 11-4-2024 | **15-4-2024** | 1.3.13 FCI MM | 0 / 0 | **10 / 10** | En efectivo (cuenta corriente en BCRA) | No | https://www.bcra.gob.ar/Pdfs/comytexord/A7988.pdf | VERIFICADO |
| 12 | A 8000 | 2-5-2024 | **15-5-2024** (sobre la proporción del promedio de saldos de abril) | Nuevo 1.3.18 cauciones bursátiles tomadoras (pasivas) en pesos; 1.3.13 FCI MM | Cauciones: sin ítem propio; FCI MM 10 | Cauciones **15% hasta 29 d / 10% desde 30 d**; FCI MM **15 / 15** | Solo efectivo en cuenta corriente en BCRA; no se admiten títulos para estos conceptos | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8000.pdf | VERIFICADO |
| 13 | A 8119 | 17-10-2024 | Cauciones colocadoras: 18-10-2024. Encajes: **1-11-2024** | 1.3.13 FCI MM; 1.3.18 cauciones tomadoras | FCI 15; cauciones 15/10 | **+5 pp**: FCI MM **20 / 20**; cauciones **20 / 15** | Habilita a las entidades a hacer cauciones bursátiles colocadoras (activas) en pesos. Títulos en pesos por suscripción primaria (excluye dollar linked y LeFi) con plazo 300-730 días según el anexo. | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8119.pdf | VERIFICADO |
| 14 | A 8124 | 1-11-2024 | 2-11-2024 | Hojas: elimina 1.3.8 y 1.9 como no vigentes; renumera (FCI MM pasa a **1.3.12**, cauciones a **1.3.13**); toca 1.3.16, 1.3.17, 1.5.1, 2.5 | n/a | Confirma FCI MM 20/20, PSP 100/100, PF hasta 29 d 25/11 | Texto de 1.3.17 excluye expresamente títulos vinculados al dólar y **Letras Fiscales de Liquidez (LeFi)** | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8124.pdf | VERIFICADO (renumeración INFERIDA del cruce con A 8134 y A 8189) |
| 15 | A 8134 | 21-11-2024 | 22-11-2024 | 1.3.16 (integración con BONTE) | Exigencias integrables con BONTE (ago-2025, may-2027, nov-2027) | La porción integrable con BONTE (incluidos **los 45 pp del 1.3.14 PSP**) puede integrarse también con los títulos públicos en pesos del 1.3.17 (suscripción primaria), "en las mismas condiciones y efectos" | Confirma cauciones 1.3.13 en 20/15 y PSP 100 | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8134.pdf | VERIFICADO |
| 16 | A 8189 | 30-1-2025 | Inversiones captadas desde **31-1-2025** | Inversiones a plazo en pesos **con opción de cancelación anticipada** que integran el haber de FCI MM | Sin régimen propio | Hasta el día anterior a la fecha en que se puede ejercer la precancelación: como plazo fijo (1.3.5.1, integrable con títulos según 1.3.17.2); desde esa fecha: como vista de FCI MM (1.3.12) | Tramo plazo fijo: integrable con títulos; tramo vista FCI: según 1.3.12 | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8189.pdf | VERIFICADO |
| 17 | A 8281 | 17-7-2025 | **1-8-2025** | 1.3.12 FCI MM (vista y precancelables desde que se puede ejercer la opción); 1.3.13 cauciones tomadoras | FCI 20; cauciones 20/15 | **+10 pp**: FCI MM **30 / 30**; cauciones **30 / 25** | 1.3.16 no alcanza a 1.3.12 ni 1.3.13 | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8281.pdf | VERIFICADO |
| 18 | A 8286 | 24-7-2025 | Operaciones concertadas desde el día siguiente a la divulgación (25-7-2025, INFERIDO) | Pases pasivos en pesos | Sin encaje específico | Misma alícuota que cauciones tomadoras según A 8281 (30 / 25) | Igual que cauciones | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8286.pdf | VERIFICADO (fecha exacta INFERIDA) |
| 19 | A 8289 | 31-7-2025 | **1-8-2025** | FCI MM (vista y precancelables), pases pasivos, cauciones tomadoras; 1.3.17.1 | FCI 30 (por A 8281); cauciones/pases 30/25 | **+10 pp adicionales**: FCI MM **40 / 40**; cauciones y pases **40 / 35**. Además: **-4 pp** en la porción de la exigencia de vista integrable con títulos del 1.3.17.1 | Menos integración con títulos en vista | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8289.pdf | VERIFICADO |
| 20 | A 8302 | 14-8-2025 | Cómputo diario: **18-8-2025**. Adicional: **19-8-2025 a 28-11-2025** | Pto. 1: integración en pesos pasa de promedio mensual a **cómputo diario** (100% cada día). Pto. 2: cargo por deficiencia = 3 veces TAMAR bancos (también excesos de PGN ME). Pto. 3: deja sin efecto 3.2.1 para pesos. Pto. 4: **+5 pp solo Grupo A** en vista (1.3.1.1, 1.3.2.1, 1.3.3.1), FCI MM, pases pasivos y cauciones tomadoras | FCI Grupo A 40 | FCI MM Grupo A **45** (Resto 40); vista Grupo A 50 | El adicional de 5 pp es integrable con títulos en pesos de suscripción primaria en licitaciones especiales desde 18-8-2025. Todas las entidades: hasta 3 pp de la vista integrables con esos títulos. Deroga traslados (1.7). | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8302.pdf | VERIFICADO |
| 21 | A 8301 | 13-8-2025 | Hojas con vigencia 8-8-2025 | Hojas del TO (sigue a A 8299, cuenta corriente en dólares) | n/a | Vista 45/20; PF Grupo A 25/14/4/0; Resto 11/7/2/0 (foto previa a A 8306) | n/a | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8301.pdf | VERIFICADO |
| 22 | A 8306 | 25-8-2025 | Alícuotas: **1-9-2025**. Integración: 25-8-2025 | Pto. 1: **+3,5 pp a todas las obligaciones en pesos sujetas a encaje** (vista, plazo, UVA, FCI MM, cauciones, cuentas especiales, etc.). Pto. 2: +2 pp en la porción de vista (1.3.1.1, 1.3.2.1, 1.3.3.1) integrable con títulos | FCI 40 (Resto) / 45 (Grupo A); PF Grupo A 25/14/4/0 | FCI MM **43,5** (Resto) / **48,5** (Grupo A); PF Grupo A 28,5/17,5/7,5/3,5; Resto 14,5/10,5/5,5/3,5; UVA 10,5/8,5/6,5/3,5 | Los 3,5 pp y los 2 pp integrables con títulos del 1.3.17 adquiridos por suscripción primaria desde 25-8-2025 con plazo mínimo de 60 días | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8306.pdf | VERIFICADO (cifras resultantes INFERIDAS por suma; el TO vigente confirma las de plazo fijo y UVA) |
| 23 | A 8350 | 30-10-2025 | **1-11-2025** | Cómputo de la integración en pesos (pto. 1 de A 8302) | Cómputo diario 100% | Vuelve al **promedio mensual de saldos diarios**, con **mínimo diario del 95%** de la exigencia total del período | n/a | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8350.pdf | VERIFICADO |
| 24 | A 8355 | 20-11-2025 | Ptos. 1-3: **1-12-2025**. Pto. 4: 20-11-2025. Pto. 5: hasta 31-3-2026 | Pto. 1: quita el adicional de 3,5 pp en vista (1.3.1.1, 1.3.2.1, 1.3.3.1), judiciales a la vista (1.3.7.1), **FCI MM (1.3.12)** y pases/cauciones tomadoras (1.3.13.1). Pto. 2: +3,5 pp de esas obligaciones integrables con títulos. Pto. 3: mínimo diario **75%**. Pto. 5: **prorroga el +5 pp Grupo A hasta 31-3-2026** | FCI 43,5 / 48,5 | FCI MM **40** (Resto) / **45** (Grupo A); cauciones/pases 40/35 (+5 Grupo A). **Plazo fijo y UVA conservan el +3,5** | Títulos 1.3.17 por suscripción primaria desde 25-8-2025 (pto. 2) o desde 20-11-2025 (ptos. 4-5), plazo mínimo 60 días | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8355.pdf | VERIFICADO |
| 25 | A 8397 | 5-2-2026 | Operaciones desde 6-2-2026; ptos. 4-5 desde la posición de feb-2026 | 1.3.6 (líneas del exterior con vinculadas, 20% hasta 179 d), 1.1.2.3, deroga 1.4.1.4; **traslado** en pesos hasta 5% de la exigencia, a compensar el mes siguiente; deroga pto. 3 de A 8302 | Sin traslado en pesos | Traslado de hasta 5% | n/a | No | https://www.bcra.gob.ar/archivos/Pdfs/comytexord/A8397.pdf | VERIFICADO |
| 26 | (vencimiento del adicional de A 8302/A 8355) | n/a | **1-4-2026** (no renovado) | +5 pp Grupo A en vista, FCI MM, pases y cauciones | FCI Grupo A 45; vista Grupo A 50 | FCI MM **40 / 40**; vista 45 / 20 | n/a | n/a | Bloomberg Línea, 26-3-2026 ("BCRA no renovará norma clave..."); el TO al 29/05/26 muestra 40/40 y 45/20 | INFERIDO (secundario) + coherente con TO vigente |
| 27 | A 8423 | 16-4-2026 | **17-4-2026** | 2.3.1 integración mínima diaria en pesos; 1.3.17 y 1.3.18 (plazos de títulos) | Mínimo diario 75% | Mínimo diario **65%**; se eliminan el plazo máximo y el plazo mínimo para títulos públicos nacionales de suscripción primaria admisibles | Títulos de suscripción primaria sin límite de plazo | No | https://www.bcra.gob.ar/Pdfs/comytexord/A8423.pdf | VERIFICADO |
| 28 | A 8443 | 29-5-2026 | 30-5-2026 | Aclaración normativa en el antepenúltimo párrafo del punto 1.3 (deriva de A 8423) | n/a | Sin cambios de alícuotas | Confirma integración con títulos en pesos (incluye CER y BONO DUAL, excluye dollar linked) de suscripción primaria o recibidos en canjes | No | https://www.bcra.gob.ar/archivos/Pdfs/comytexord/A8443.pdf | VERIFICADO |

### Foto vigente (TO al 29/05/26, última A 8443), en %

| Punto | Concepto | Grupo A | Resto |
|---|---|---|---|
| 1.3.1.1 / 1.3.2.1 / 1.3.3.1 | Vista en pesos (cuenta corriente, caja de ahorros, otras vista, descubiertos no utilizados) | 45 | 20 |
| 1.3.5.1 | PF en pesos: hasta 29 d / 30-59 / 60-89 / 90 o más | 28,5 / 17,5 / 7,5 / 3,5 | 14,5 / 10,5 / 5,5 / 3,5 |
| 1.3.9 | UVA/UVI: hasta 29 d / 30-59 / 60-89 / 90 o más | 10,5 / 8,5 / 6,5 / 3,5 | igual |
| 1.3.12 | Vista que constituye el haber de FCI MM | **40** | **40** |
| 1.3.13.1 | Pases pasivos y cauciones tomadoras en pesos: hasta 29 d / 30 d o más | **40 / 35** | **40 / 35** |
| 1.3.14 | Fondos de clientes de PSPOCP | **100** | **100** |
| 1.3.15.1 | Cuentas especiales en pesos (agro, exportadores) | 3,5 | 3,5 |
| 1.3.16 | Integración con BONTE 23-5-2027 y 23-11-2027 (o títulos del 1.3.17) | hasta 45 pp del 1.3.14; 5 pp de PF tramos i-ii; 2 pp tramo iii; Grupo A 5 pp de vista | igual salvo vista |
| 1.3.17.1 | Vista integrable con títulos de suscripción primaria | hasta 8,5 pp | hasta 14,5 pp |
| 1.3.17.2 | PF de titulares privados y SPNF (excluye UVA 1.3.9 y FCI MM 1.3.12) | toda la exigencia | toda la exigencia |
| 1.3.17.3 | Otras: incluye hasta 3,5 pp de 1.3.12 (FCI MM) y 1.3.13.1 (cauciones) | 3,5 pp | 3,5 pp |
| 2.3.1 | Integración mínima diaria en pesos | 65% de la exigencia del período | 65% |

Observaciones: (a) en el TO vigente **no existe un ítem diferenciado para cuentas corrientes remuneradas de personas jurídicas**: tributan como vista (1.3.1.1 / 1.3.2.1). (b) La integración con LELIQ/NOBAC sigue mencionada en el texto, pero esos instrumentos ya no se emiten (los pases pasivos reemplazaron a las LELIQ en 2023-2024 y luego las LeFi, que están expresamente excluidas). (c) Fuente: https://www.bcra.gob.ar/Pdfs/texord/t-efemin.pdf (VERIFICADO vía WebFetch).

### Trayectoria resumida de la alícuota sobre la vista de FCI MM

| Desde | Resto de entidades | Grupo A / G-SIB | Norma |
|---|---|---|---|
| antes del 24-4-2020 | vista general 20 (INFERIDO) | vista general 45 (INFERIDO) | A 6616 |
| 24-4-2020 | 0 | 0 | A 6992 |
| 15-4-2024 | 10 | 10 | A 7988 |
| 15-5-2024 | 15 | 15 | A 8000 |
| 1-11-2024 | 20 | 20 | A 8119 |
| 1-8-2025 | 40 (30 por A 8281 + 10 por A 8289) | 40 | A 8281 y A 8289 |
| 19-8-2025 | 40 | 45 | A 8302 |
| 1-9-2025 | 43,5 | 48,5 | A 8306 |
| 1-12-2025 | 40 | 45 | A 8355 |
| 1-4-2026 | 40 | 40 | vencimiento no renovado (INFERIDO, secundario; consistente con TO) |

Desde 31-1-2025 la porción de precancelables de FCI MM previa a la fecha de ejercicio tributa como plazo fijo (A 8189); desde 1-8-2025 A 8281/8289 incluyen explícitamente a las precancelables (desde la fecha de ejercicio) en la alícuota FCI MM.

### Trayectoria de cauciones tomadoras / pases pasivos (hasta 29 d / 30 d o más)

17-4-2020: bancos no pueden operar cauciones (A 6978). 15-5-2024: 15/10 (A 8000). 1-11-2024: 20/15 (A 8119). 25-7-2025: los pases pasivos se igualan a cauciones (A 8286). 1-8-2025: 30/25 (A 8281) y 40/35 (A 8289). 19-8-2025 a 31-3-2026: +5 Grupo A (A 8302, A 8355). 1-9-2025 a 30-11-2025: +3,5 (A 8306, A 8355). Vigente: 40/35.

## 2. Correcciones a los hitos dados

1. **A 6885 (ene-2020) no es una norma de encajes.** Es la Com. A 6885 del 30-1-2020 que aprueba las normas sobre "Proveedores de servicios de pago que ofrecen cuentas de pago" (PSPOCP): obliga a mantener el 100% de los fondos de clientes en cuentas a la vista en pesos en bancos y permite invertirlos en FCI de mercado de dinero a pedido del cliente. No fija alícuota de Efectivo Mínimo. Es el origen del canal PSP hacia FCI MM, no un cambio de encaje.
2. **A 6992**: correcta en número y en 0%, pero la fecha es **emisión 23-4-2020, vigencia 24-4-2020**. Crea el ítem propio para FCI MM (antes esos depósitos caían en la alícuota general de vista, INFERIDO).
3. **Punto del TO**: el ítem FCI MM fue **1.3.13** desde al menos dic-2021 hasta oct-2024 (A 7429, A 7573, A 7988, A 8000, A 8119 lo citan así); pasó a **1.3.12** con las hojas de A 8124 (nov-2024). Para el período abr-2024 a oct-2024 citar "1.3.13".
4. 10% desde 15-4-2024: **correcto** (A 7988, emitida 11-4-2024).
5. 15% desde 15-5-2024: **correcto**, norma **A 8000** (2-5-2024), que además crea el encaje de cauciones tomadoras (15/10).
6. 20% desde 1-11-2024: **correcto**, norma **A 8119** (17-10-2024), +5 pp también a cauciones.
7. **40% desde 1-8-2025: correcto en el nivel pero son dos normas**: A 8281 (17-7-2025, +10 pp: 20 a 30) y A 8289 (31-7-2025, +10 pp adicionales: 30 a 40), ambas con vigencia 1-8-2025. El 30% nunca rigió un día completo.
8. **43,5% sep-nov 2025: correcto solo para entidades fuera del Grupo A.** Para Grupo A y G-SIB la alícuota FCI MM fue **45% desde 19-8-2025** (A 8302, +5 pp) y **48,5% de 1-9 a 30-11-2025**.
9. **40% desde dic-2025: correcto solo para el Resto.** Grupo A quedó en **45% de 1-12-2025 a 31-3-2026** porque A 8355 prorrogó el +5 pp de A 8302 hasta 31-3-2026. El 40% uniforme rige desde 1-4-2026 (no renovación; fuente secundaria más TO vigente).
10. A 8355 (20-11-2025): además de quitar los 3,5 pp, **llevó el mínimo diario al 75%** y permitió integrar 3,5 pp de vista/FCI/cauciones con títulos. **No** quitó el +3,5 de plazo fijo y UVA, que sigue vigente.
11. **PSP**: A 7429 correcta (emisión 30-12-2021, vigencia 1-1-2022, 100%, punto 1.3.14). A 7611 correcta: 22-9-2022, hasta 45 pp integrables con el **Bono del Tesoro en pesos vto. 23-5-2027** (TY27P, el llamado "BONTE 2027"). Falta en la lista: **A 8134** (21-11-2024, vig. 22-11-2024), que permite integrar esos 45 pp también con títulos del 1.3.17 (Lecap/Boncap y otros en pesos por suscripción primaria).
12. **Cauciones (may-2024?)**: correcto, A 8000 vigente 15-5-2024. Pases pasivos: se suman recién con **A 8286** (24-7-2025).
13. **Precancelables (ene-2025?)**: correcto, **A 8189** (30-1-2025, captaciones desde 31-1-2025), pero alcanza solo a las inversiones a plazo precancelables **que integran el haber de FCI MM**, no a todo plazo fijo precancelable.
14. **Integración diaria vs promedio (jun/ago-2025)**: no hay norma de junio-2025 en este punto. La secuencia es: A 8302 (cómputo diario desde **18-8-2025**), A 8350 (vuelta a promedio mensual con mínimo diario 95% desde **1-11-2025**), A 8355 (mínimo diario **75%** desde 1-12-2025), A 8423 (**65%** desde 17-4-2026).
15. **Normas pedidas**: A 7988 = FCI MM 10%; A 8119 = FCI MM y cauciones +5 pp y habilita cauciones colocadoras; A 8281 = FCI MM y cauciones +10 pp; A 8289 = otros +10 pp y -4 pp de integración con títulos en vista. Ninguna tiene considerandos.
16. **Posición trimestral**: no se encontró en el TO ni en las normas leídas una posición trimestral en pesos 2019-2026. Lo que existe es la opción de **posición conjunta julio-diciembre** (A 6728, 2019) y el **traslado de hasta 5%** (A 8397, desde posición feb-2026).
17. **LEFI**: no son admisibles para integrar encajes; el 1.3.17 las excluye expresamente (texto incorporado con A 8124 / A 8119).

## 3. Huecos no cerrados

1. **Descarga de PDF**: no fue posible (proxy bloquea bcra.gob.ar para curl). Todo se leyó vía WebFetch con extracción resumida. Conviene descargar desde otra máquina los PDF citados y cotejar cifras, en especial A 6616, A 7536 y la foto vigente.
2. **Cupo de WebFetch agotado** antes de leer: A 8061 (jul-2024, probable salida de LELIQ / LeFi), A 8252, A 8288 (toca 1.3.10), A 8246, A 8264, A 7923, A 7775, A 7767, A 7717, A 7637, A 7614, A 7545, A 7432, A 7430, A 7383, A 7295, A 7290, A 7092, A 7047, A 7029, A 7018, A 7016, A 6817, A 6740, A 6738, A 6719, A 6776, A 6871, A 7046, A 7254, A 7661, A 7795, A 7758, A 7983, A 8021, A 8159, A 7939, A 6638, A 7556, A 7570, A 7571. Todas figuran en la tabla de origen del TO como modificatorias de 1.3.16, 1.3.17, 1.4, 1.5, 2.3 o 3.1.1 (integración con títulos, franquicias, exigencia diaria, cargos). En su mayoría tocan **formas de integración** (porcentajes integrables con LELIQ/NOBAC/títulos) y **franquicias** (deducciones por préstamos: Ahora 12, MiPyME, etc.), no las alícuotas de FCI MM, PSP o cauciones.
3. **Trayectoria de la porción de vista integrable con títulos (1.3.17.1)** entre 2022 (4 pp Grupo A / 10 pp Resto) y hoy (8,5 / 14,5): no reconstruida norma por norma. Sabemos A 8289 (-4 pp), A 8302 (+3 pp para todas), A 8306 (+2 pp), A 8355 (+3,5 pp); faltan las intermedias de 2022-2024.
4. **Alícuota previa a A 6992 para la vista de FCI MM**: se infiere 45/20 (vista general), no verificado con texto de la época.
5. **Fecha exacta de vigencia de A 8286** (día siguiente a la divulgación): se asumió 25-7-2025.
6. **Fin del +5 pp Grupo A**: respaldo secundario (Bloomberg Línea, 26-3-2026); no se encontró una comunicación que lo declare vencido (no hacía falta: vencía por plazo). Consistente con el TO al 29/05/26.
7. **Rehabilitación de cauciones tomadoras para bancos** después de A 6978 (2020): no se identificó la norma que las volvió a permitir antes de A 8000 (may-2024). A 8119 habilita las colocadoras.
8. **A 6978** aparece citada en la tabla de origen como modificatoria de 1.3.5, pero su texto leído solo prohíbe cauciones; puede ser error del extractor.
9. **Remuneración de encajes y cuentas corrientes remuneradas de PJ**: el TO no tiene alícuota diferenciada; no se revisaron normas de Depósitos/Tasas de interés sobre remuneración.
10. **Hitos de 2019-2020 por tamaño de entidad**: la diferenciación Grupo A vs Resto viene de A 6616 (dic-2018) y se mantiene. No se revisaron las reducciones transitorias de 2020 por franquicias (financiaciones al 24% a MiPyME, Ahora 12, A 6937 / A 6858 y similares), que figuran en 1.5.1.
11. **Plazo residual de títulos admitidos** (300-730 días en A 8119; 760 días en A 8281; mínimo 60 días en A 8306; eliminación de plazos en A 8423): reportado por el extractor, conviene cotejar.

## Fuentes secundarias consultadas

- Bloomberg Línea, 26-3-2026, "BCRA no renovará norma clave del apretón monetario preelectoral y encajes bajarán en abril": https://www.bloomberglinea.com/latinoamerica/argentina/primicia-bcra-no-renovara-norma-clave-del-apreton-monetario-preelectoral-y-encajes-bajaran-en-abril/
- BCRA, Anexo normativo del Informe de Estabilidad Financiera, 1er semestre 2026: https://www.bcra.gob.ar/archivos/Pdfs/PublicacionesEstadisticas/informes/anexo-normativo-informe-estabilidad-financiera-1-semestre-2026.pdf (confirma A 8397 y A 8423 como únicas medidas de Efectivo Mínimo del semestre)
