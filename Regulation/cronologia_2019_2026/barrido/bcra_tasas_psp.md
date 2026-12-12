# Barrido BCRA: tasas pasivas reguladas, precancelables, absorción monetaria, PSP y restricciones bancarias (2019-2026)

Fecha del barrido: 5 y 6 de diciembre de 2026. Bloques (a) a (e) según el pedido. No cubre alícuotas de encaje: ver `bcra_encajes.md` (cruces marcados con "Cruce encajes").

## Método y advertencias

- **Acceso.** `curl` a bcra.gob.ar (y a cualquier host) devuelve 403 en el proxy de esta sesión, así que no se pudieron descargar los PDF a /tmp/bcra2 ni usar pdftotext. Todos los textos primarios se leyeron con WebFetch, que pasa el PDF por un extractor-resumidor. **VERIFICADO** significa que se leyó el PDF primario del BCRA (`/Pdfs/comytexord/A####.pdf` o el texto ordenado). Las cifras vienen del resumen que devuelve la herramienta, no de una lectura línea por línea, así que conviene cotejar los números clave contra el PDF antes de publicar.
- **INFERIDO (oficial).** Dato tomado de un resumen del propio BCRA (anexos normativos del IEF/IIF, `NormativaMMAA.pdf` del Informe sobre Bancos, Informe Monetario Mensual, notas de prensa) sin leer la Comunicación A.
- **INFERIDO (secundario).** Prensa (Ámbito, Bloomberg Línea, La Nación, Cronista) o títulos de resultados de búsqueda.
- **Cupo.** WebFetch tiene un tope de 100 llamadas por hora compartido con los otros agentes, y se agotó varias veces. Lo que quedó sin leer figura en "Huecos".
- **Considerandos.** Ninguna Comunicación A leída trae considerandos: todas son "Comunicación + resolución + anexo". La motivación aparece solo en las notas de prensa del BCRA.
- **Notación.** TNA = tasa nominal anual. TPM = tasa de política monetaria. PH = personas humanas. PJ = personas jurídicas. SPNF = sector privado no financiero. Los links primarios siguen el patrón https://www.bcra.gob.ar/Pdfs/comytexord/A####.pdf (también existe la variante /archivos/Pdfs/comytexord/).

## Correcciones a los números sugeridos

| Sugerido | Corrección |
|---|---|
| A 6980 (abr-2020) introduce la tasa mínima | **Correcto.** Emitida el 16-4-2020, rige desde el 20-4-2020: 70% de LELIQ para PH, hasta $1 millón. |
| A 7968 elimina la tasa mínima (mar-2024) | **Incorrecto.** La A 7968 (22-2-2024) es de Exterior y cambios. La eliminación es la **A 7978** (11-3-2024, rige desde el 12-3-2024). |
| A 8059 crea la LEFI / termina los pases | **Incorrecto o sin verificar.** La operatoria de LEFI y la suspensión de los pases pasivos en la rueda BCRA están en la **A 8060** (11-7-2024, rige desde el 22-7-2024). La **A 8061** (11-7-2024) excluye las LEFI de los límites de financiamiento al sector público y no las admite para encaje. No se leyó la A 8059. |
| A 7429 (ene-2022), contexto PSP | **No es una norma de PSP propiamente dicha.** Es Efectivo Mínimo: encaje del 100% sobre los saldos de las cuentas donde los PSPCP depositan los fondos de sus clientes (emitida el 30-12-2021, rige desde el 1-1-2022). Ver `bcra_encajes.md`. |
| A 7825 (ago-2023), traslado de rendimientos | **Correcto.** Emitida el 24-8-2023, rige desde el 25-8-2023: obliga a trasladar a los clientes el 100% de la remuneración. La derogó la **A 8038** (6-6-2024, rige desde el 7-6-2024). |
| Cambio de referencia de LELIQ a pases en jul-2023 | **No se encontró ningún cambio en jul-2023.** Las LELIQ a 28 días fueron la TPM hasta el 18-12-2023, cuando el BCRA pasó la TPM a los pases pasivos a 1 día (100%) y dejó de licitar LELIQ. Lo que sí cambió antes fue la referencia de la tasa mínima: desde ene-2022 (A 7432) dejó de ser "LELIQ de menor plazo" y pasó a ser "tasa de Política Monetaria". |
| Fin de LELIQ en dic-2023 / ene-2024 | **Dic-2023.** La decisión es del 18-12-2023 (nota de prensa). El stock remanente venció dentro del plazo de 28 días. |
| Desarme de LEFI 10-7-2025 | **Correcto** (IMM jul-2025). Se anunció alrededor del 9-6-2025. |
| Puts rescatados en 2025 | **Parcial.** Hubo dos rescisiones: jul-2024 (~$13,17 billones, cerca del 78% del stock) y el **10-6-2025**, que eliminó el saldo remanente ($5,9 billones). |
| A 8246 (UVA precancelable) | **Correcto.** Emitida el 30-5-2025, rige desde el 2-6-2025. Deja sin efecto la A 6871 y complementarias, con lo que termina la obligación de ofrecer el UVA precancelable, y fija un plazo mínimo de 90 días. |
| Tabla IIF 1S-2022, ago-2022: "61,5 / 61" | **Error del anexo.** La A 7577 (primaria) fija 69,5% para PH hasta $10 millones y 61% para el resto, desde el 12-8-2022. |

---

## (a) Tasas mínimas de plazo fijo en pesos (punto 1.11.1 de "Depósitos e inversiones a plazo")

Alcance general: plazos fijos a tasa fija en pesos, no ajustables por UVA/UVI. Las renovaciones cuentan como operaciones nuevas. En titularidades conjuntas el monto se prorratea. Quedan excluidos los deudores de las líneas al 24% (desde A 7027).

| # | Norma | Emisión | Vigencia | Entidades obligadas | Cobertura | Regla antes | Regla después (tasa) | Consid. | Link | Estado |
|---|---|---|---|---|---|---|---|---|---|---|
| a1 | A 6980 | 16-4-2020 | 20-4-2020 | Todas | PH, hasta $1 M por entidad (transitoriamente por certificado) | Tasa libre | Mín. = 70% del promedio simple de LELIQ de menor plazo de la semana previa (publicada los viernes). Con LELIQ al 38%: 26,6%. Además, esos PF quedan fuera de la exclusión del seguro de depósitos por tasa (pto. 5.2.2). | No | A6980.pdf | VERIFICADO |
| a2 | A 7000 | 30-4-2020 | 1-5-2020 | Todas | PH, hasta **$4 M** | 70%, hasta $1 M | 70% de LELIQ, hasta $4 M | No | A7000.pdf | VERIFICADO |
| a3 | A 7018 (pto. 1) | 14-5-2020 | 18-5-2020 | Todas | **Todo el SPNF (PH y PJ), sin tope de monto** | Solo PH, hasta $4 M | 70% de LELIQ (26,6%) para todo el SPNF. La misma norma permite integrar encaje de PF con LELIQ (cruce encajes). | No | A7018.pdf | VERIFICADO |
| a4 | A 7027 | 28-5-2020 | 1-6-2020 | Grupo A y G-SIB (optativa para el resto) | SPNF, excluidos los deudores de líneas al 24% (DDJJ si supera $1 M) | 70% | **79%** de LELIQ (30%). Las entidades que pagan la tasa mínima amplían su posición neta excedente de LELIQ en el 18% de sus PF del SPNF. | No | A7027.pdf | VERIFICADO |
| a5 | A 7078 | 30-7-2020 | 1-8-2020 | Grupo A y G-SIB (optativa para el resto) | Se abren dos tramos: (i) PH hasta $1 M; (ii) resto | 79% para todos | (i) **87%** de LELIQ (33,06%). (ii) sigue en 79% (INFERIDO). Desde sep-2020: +13% de posición LELIQ. Coeficiente de precancelación UVA: 0,75. | No | A7078.pdf | VERIFICADO (tramo ii INFERIDO) |
| a6 | A 7139 | 15-10-2020 | 16-10-2020 y 21-10-2020 | Ídem | (i), (ii) y nuevo pto. 1.11.1.2 | Referencia: promedio semanal de LELIQ | La referencia pasa a ser la LELIQ del **día anterior** (publicación diaria). Desde el 16-10: 91,89% (i) y 86,49% (ii). Desde el 21-10: 94,44% (i), 88,89% (ii), 73,89% (1.11.1.2). UVA: 0,7917. En TNA, con LELIQ bajando de 38% a 36%: (i) quedó cerca de 34%. | No | A7139.pdf | VERIFICADO (TNA INFERIDA) |
| a7 | A 7160 | 12-11-2020 | 13-11-2020 y 18-11-2020 | Ídem | Ídem | Ver a6 | Desde el 13-11: 102,78% (i) / 94,44% (ii) / 79,44%. Desde el 18-11: 97,37% / 89,48% / 75,26%, que con LELIQ al 38% dan **37% TNA (PH hasta $1 M) y 34% (resto)**. UVA: 0,8026 (30,5%). Las entidades con PF < 10% de sus depósitos en pesos del SPNF no pueden comprar LELIQ excedente ni hacer pases a 7 días. | No | A7160.pdf | VERIFICADO |
| a8 | (sin cambios) | | 18-11-2020 a 6-1-2022 | | | | 37% / 34% durante todo 2021 (LELIQ fija en 38%) | | | INFERIDO (no hubo cambios de LELIQ en 2021; no se barrieron todos los Normativa de 2021) |
| a9 | A 7432 | 6-1-2022 | 7-1-2022 | **Grupos A y B** y G-SIB | (i) PH hasta **$10 M**; (ii) resto del SPNF | % de LELIQ | La referencia pasa a ser la **TPM del día anterior**. (i) 97,5% = **39%**; (ii) 92,5% = **37%** (TPM 40%). UVA: TP = TPM x 0,85 (34%). Posición LELIQ atada al saldo de PF del SPNF (cruce e). | No | A7432.pdf | VERIFICADO |
| a10 | A 7474 | 22-3-2022 | 23-3-2022 | Ídem | Ídem | 39 / 37 | (i) 97,75% = **43,5%**; (ii) 93,26% = **41,5%**. UVA 38,5%. | No | A7474.pdf | INFERIDO (oficial: Normativa0322) |
| a11 | A 7491 | 13-4-2022 | 18-4-2022 | Ídem | Ídem | 43,5 / 41,5 | **46% / 44%**. UVA 41%. | No | A7491.pdf | INFERIDO (oficial: Normativa0422) |
| a12 | A 7512 | may-2022 | 12-5-2022 | Ídem | Ídem | 46 / 44 | **48% / 46%** (TPM 49%). UVA: coeficiente 0,8776. | No | A7512.pdf | INFERIDO (oficial: IIF 1S-2022) |
| a13 | A 7527 | jun-2022 | 16-6-2022 | Ídem | Ídem | 48 / 46 | **53% / 50%** (TPM 52%). UVA 0,9231. | No | A7527.pdf | INFERIDO (oficial: IIF) |
| a14 | A 7561 | 28-7-2022 | 28/29-7-2022 | Ídem | Ídem | 53 / 50 | **61% / 54%** (TPM 60%). UVA 0,9333. | No | A7561.pdf | INFERIDO (oficial: IIF) |
| a15 | A 7577 | 11-8-2022 | 12-8-2022 | Ídem | Ídem | 61 / 54 | (i) 100% TPM = **69,5%**; (ii) 87,77% = **61%**. UVA: 0,9424 (65,5%). | No | A7577.pdf | VERIFICADO |
| a16 | A 7605 | 15-9-2022 | 16-9-2022 | Ídem | Ídem | 69,5 / 61 | (i) 100% = **75%**; (ii) 88,67% = **66,5%**. UVA: 0,9467 (71%), o 0,9733 (73%) si el plazo es de 180 días o más y se mantiene 120 días o más. | No | A7605.pdf | VERIFICADO |
| a17 | A 7726 | mar-2023 | 17-3-2023 | Ídem | Ídem | 75 / 66,5 | TPM 78%. Tasa mínima PH: 78% (INFERIDO). UVA: 0,9487, o 0,9744 (76%) en el tramo largo. | No | A7726.pdf | INFERIDO (oficial: IIF 2S-2022) |
| a18 | A 7745 | 20-4-2023 | 21-4-2023 | Ídem | Ídem | 78 / ? | TPM 81%. PH: 81% (INFERIDO). UVA: coeficiente 1 (81%) en el tramo largo. | No | A7745.pdf | INFERIDO (oficial: IIF) |
| a19 | A 7751 | 27-4-2023 | 28-4-2023 | Ídem | (i) PH hasta **$30 M** con plazo contractual **< 120 días**; (ii) resto | PH hasta $10 M | (i) **91%**; (ii) **85,5%** (TPM 91%). UVA: 86,1% (88,1% en el tramo largo). | No | A7751.pdf | VERIFICADO |
| a20 | A 7767 | 15-5-2023 | 16-5-2023 | Ídem | Ídem | 91 / 85,5 | **97% / 90%**. UVA 91,8% / 93,8%. | No | A7767.pdf | INFERIDO (oficial: IIF 1S-2023) |
| a21 | A 7822 | 14-8-2023 | 15-8-2023 | Ídem | Ídem | 97 / 90 | **118% / 111%**. UVA 108,93% / 110,93%. | No | A7822.pdf | INFERIDO (oficial: IIF) |
| a22 | A 7862 | 12-10-2023 | 17-10-2023 | Ídem | Ídem | 118 / 111 | **133% / 126%**. UVA 122,8% / 125,02%. | No | A7862.pdf | INFERIDO (oficial: IIF) |
| a23 | A 7922 (pto. 1) | 18-12-2023 | 19-12-2023 | Grupos A y B y G-SIB | PH hasta $30 M (< 120 días) y resto | 133 / 126 | **110% TNA** en ambos tramos: 1.11.1.1 y 1.11.1.2 dicen "TNA del 110 %" (la TPM pasa a ser la de pases a 1 día, 100%). Por primera vez la mínima queda **por encima** de la TPM. | No | A7922.pdf | VERIFICADO |
| a24 | **A 7978** | 11-3-2024 | **12-3-2024** | Todas | Todo el 1.11.1 | 110% | **Eliminada**: "Según la tasa que libremente se convenga". Ese mismo día la TPM bajó de 100% a 80%. | No | A7978.pdf | VERIFICADO |
| a25 | t-depinv vigente | TO al 2026 | | | | | No hay tasa mínima. Los PF a tasa fija y las inversiones a plazo tienen tasa libre (1.11.1, 3.5.1). | | Texord/t-depinv.pdf | VERIFICADO |

**Pisos o topes en cuentas a la vista.** No se encontró ninguno en 2019-2026. El TO "Depósitos de ahorro, cuenta sueldo y especiales" (al 29-10-2026) fija tasa libre en caja de ahorros (1.9.1), cuenta sueldo (2.7) y cuenta corriente especial de PJ (3.4.7). Las únicas excepciones son los círculos cerrados (piso igual a la tasa de caja de ahorros, techo igual a la de PF a 30 días) y el fondo de cese laboral (tasa de 0 o más). VERIFICADO (TO t-depaho).

---

## (b) Plazo fijo precancelable (UVA y en pesos)

| # | Norma | Emisión | Vigencia | Instrumento | Regla antes | Regla después | Consid. | Link | Estado |
|---|---|---|---|---|---|---|---|---|---|
| b0 | A 2482 y otras (TO 2.3) | antes de 2019 | | Inversiones a plazo con cancelación anticipada (genéricas) | | Plazo mínimo general 180 días; tasa de precancelación fija y libremente convenida (2.3.4); precio de la opción (2.3.5). Es el régimen que usan, por ejemplo, los "PF precancelables" de FCI MM. | | t-depinv.pdf | VERIFICADO (TO vigente) |
| b1 | **A 6871** | 16-1-2020 | 1-2-2020 | **UVA precancelable para PH** (nuevo pto. 2.8) | Sin obligación | **Obligación de ofrecerlo** a PH por todos los canales. Plazo mínimo 90 días, precancelable desde el día 30 con 5 días hábiles de preaviso. Tasa de precancelación TP = TL x 0,70 (TL = LELIQ de menor plazo, promedio de 5 días hábiles), publicada a diario. Interés UVA: 1% o más. Sin plazo residual para encaje (cruce). | No | A6871.pdf | VERIFICADO |
| b2 | A 7078 (pto. 3) | 30-7-2020 | ago-2020 | Coef. UVA | 0,70 | 0,75 | No | A7078.pdf | VERIFICADO |
| b3 | A 7139 | 15-10-2020 | 21-10-2020 | Coef. UVA | 0,75 | 0,7917, con LELIQ del día anterior | No | A7139.pdf | VERIFICADO |
| b4 | A 7160 | 12-11-2020 | 13 y 18-11-2020 | Coef. UVA | 0,7917 | 0,8472 y luego 0,8026 (30,5%) | No | A7160.pdf | VERIFICADO |
| b5 | A 7432 | 6-1-2022 | 7-1-2022 | Coef. UVA | x LELIQ | TP = **TPM** x 0,85 (34%) | No | A7432.pdf | VERIFICADO |
| b6 | A 7474 / 7491 / 7512 / 7527 / 7561 | mar a jul-2022 | | Coef. UVA | | 38,5% (mar), 41% (abr), 0,8776 (may), 0,9231 (jun), 0,9333 (jul) | No | | INFERIDO (oficial) |
| b7 | A 7577 | 11-8-2022 | 12-8-2022 | Coef. UVA | 0,9333 | 0,9424 (65,5%) | No | A7577.pdf | VERIFICADO |
| b8 | **A 7585** | 25-8-2022 | 26-8-2022 | UVA precancelable, **tramo largo** | Coeficiente único | Si el plazo contractual es de 180 días o más y el efectivo de 120 o más: coeficiente 0,9712 (67,5%); el resto, 0,9424 (65,5%). Mínimo 90 días, precancelable desde el día 30, preaviso de 5 días hábiles. Obligación de ofrecerlo por todos los canales. Los UVA precancelables computan en el tope de $10 M de la tasa mínima. | No | A7585.pdf | VERIFICADO |
| b9 | A 7605 → A 7862 | sep-2022 a oct-2023 | | Coeficientes UVA (ver a16 a a22) | | Tramo general / largo: 71/73 (sep-22); 76 (mar-23, largo); 81 (abr-23); 86,1/88,1 (abr-23); 91,8/93,8 (may-23); 108,93/110,93 (ago-23); 122,8/125,02 (oct-23) | No | | Mixto (ver a) |
| b10 | **A 7922** (pto. 2) | 18-12-2023 | 19-12-2023 | Tasa de precancelación UVA | Coeficiente x TPM | **Libremente convenida** (se elimina el piso). Se mantienen los 90 días, la precancelación desde el día 30 y la liquidación en pesos. Según la nota de prensa, los bancos deben seguir ofreciéndolo. | No | A7922.pdf | VERIFICADO |
| b11 | **A 7929** | 28-12-2023 | 29-12-2023 | UVA precancelable | Mínimo 90 días | Plazo mínimo **180 días** (precancelable desde el día 30, preaviso de 5 días hábiles). Oferta obligatoria **hasta $5 M por cliente** (pueden aceptar más). Interés del 1% o más. | No | A7929.pdf | VERIFICADO |
| b12 | **A 8246** | 30-5-2025 | **2-6-2025** | UVA precancelable | Obligación de ofrecerlo; 180 días | Deja sin efecto la A 6871 y complementarias: **termina la obligación de ofrecerlo**. Los UVA precancelables captados de PH quedan en el pto. 2.3 (inversiones con cancelación anticipada) con **plazo mínimo de 90 días**. | No | A8246.pdf | VERIFICADO |
| b13 | A 8189 | 30-1-2025 | | Inversiones a plazo **de FCI MM** con cancelación anticipada | | Para encaje, se tratan como PF hasta el día previo a la opción y después como vista del FCI (cruce encajes; luego A 8281 y A 8289 las suben). | No | A8189.pdf | INFERIDO (oficial: IEF 1-2025) |

**Precancelable en pesos (no UVA).** No se encontró una norma que lo cree en 2019-2026 ni que obligue a ofrecerlo. Opera bajo el régimen genérico del pto. 2.3: mínimo 180 días según el TO actual (30 días para el sector público), opción del inversor y tasa de precancelación fija y libre. En la práctica, las "cuentas/PF precancelables" que usan los FCI MM entran por este punto. Hueco: rastrear si alguna norma bajó el mínimo de 180 días para otros titulares (la tabla de origen del 2.3 cita A 4754, 5149, 5945, 6125, 6494 y 8246).

---

## (c) Tasa de política y absorción: LELIQ, pases, LEFI, puts, régimen posterior

| # | Fecha (vigencia) | Norma / fuente | Instrumento | Antes | Después | Link | Estado |
|---|---|---|---|---|---|---|---|
| c1 | dic-2019 | IIF/Bol1120 | LELIQ (TPM) y pases 1 día | | Promedio de dic-2019: LELIQ 61,37%, pase pasivo 1 día 53,7%. El nuevo directorio baja la LELIQ por etapas hasta 38% (mar-2020). | Bol1120.pdf | INFERIDO (oficial; fechas exactas de cada recorte sin barrer) |
| c2 | 2020 | A 7018 / A 7027 / A 7078 | LELIQ como encaje y posición excedente | | LELIQ integrable para el encaje de PF (18-5-2020). Posición excedente ampliada en +18% (jun) y +13% (sep) de los PF captados a tasa mínima. | ver (a) | VERIFICADO |
| c3 | sep a nov-2020 | Bol1120 y A 7139 / A 7160 | Pases pasivos 1 día; LELIQ | Pase 1 día 19% (sep) | Pases 1 día suben (oct: promedio 27,6%) hasta **32%**. Pases 7 días **36,5%** desde el 13-11-2020. LELIQ baja a ~36% en oct y vuelve a **38%** en nov. Restricción de LELIQ y pases a 7 días para entidades con PF < 10% (A 7160). | Bol1120.pdf, A7160.pdf | VERIFICADO (A 7160) / INFERIDO (niveles de pases) |
| c4 | 2021 | | LELIQ 28 días 38%, pases 1 día 32%, pases 7 días 36,5% | | Sin cambios de TPM en 2021 | | INFERIDO |
| c5 | 6/7-1-2022 | A 7432 | LELIQ 28 y 180 días; TPM | 38% | TPM (LELIQ 28 días) **40%**. Posición neta en LELIQ de menor plazo limitada al saldo promedio de PF del SPNF. LELIQ largas solo si los PF son el 20% o más de los depósitos en pesos del SPNF. Solo la LELIQ corta integra encaje. | A7432.pdf | VERIFICADO |
| c6 | 2022 | ver a10 a a16 | TPM (LELIQ 28 días) | 40 | 44,5 (mar), 47 (abr), 49 (may), 52 (jun), 60 (jul), **69,5** (11-8-2022), **75** (15-9-2022) | | INFERIDO (TPM implícita en las normas de tasa mínima, y nota de prensa del 11-8-2022) |
| c7 | 16-8-2022 | **A 7579** (12-8-2022) | **Pases pasivos del BCRA con FCI** a 1 día hábil (colateral LETFCI) | Los FCI no accedían | El BCRA ofrece pases a los FCI. Al cierre del MEP debita **todo** el saldo a la vista del FCI salvo que este pida la exclusión. La tasa la comunica el BCRA (debut cerca de 48,4% según Ámbito). | A7579.pdf | VERIFICADO |
| c8 | 23 a 27-1-2023 | Prensa | Tasa de pases para FCI | 75% de la tasa de pases de bancos (54%) | El 23-1 sube al 95% (68,4%) y el 26-1 baja al 85% (61,19%), tras el reclamo de los bancos por la salida de depósitos de FCI. | bloomberglinea 26-1-2023; ámbito n5637767 | INFERIDO (secundario) |
| c9 | 26-1-2023 | **A 7683** | Cauciones bursátiles tomadoras de bancos | Prohibidas desde la A 6978 (abr-2020) | Habilitadas en pesos, sin encaje (hasta la A 8000 de may-2024). Garantías hasta el 50% de la RPC (ampliable al 100%). | A7683.pdf | INFERIDO (oficial: Normativa0123). Cierra un hueco de `bcra_encajes.md` |
| c10 | mar a oct-2023 | ver a17 a a22 | TPM (LELIQ 28 días) | 75 | 78 (16-3), 81 (20-4), **91** (27-4), **97** (15-5), **118** (14-8), **133** (12-10) | | INFERIDO (oficial: IIF 1S-2023) |
| c11 | 18/19-12-2023 | Nota de prensa del 18-12-2023, A 7921, A 7922 | **TPM = pases pasivos a 1 día** | LELIQ 28 días 133% | Pases pasivos 1 día **100%** (rigen desde el 13-12 según la nota). **Se deja de licitar LELIQ**; el stock vence. Siguen los pases activos y los **puts**. La A 7921 excluye de los límites al sector público los títulos con put del BCRA. | bcra.gob.ar/noticias/nueva-tasa-de-politica-monetaria... | VERIFICADO (nota de prensa) |
| c12 | 12-3-2024 | Prensa / Infopases 15-3-2024 | Pases pasivos (TPM) | 100 | **80%**. Pases activos 120%. Pase FCI a 3 días: 68%. | Infopases.pdf | VERIFICADO (dato del informe diario) |
| c13 | 11-4-2024 | Prensa | TPM | 80 | **70%** | | INFERIDO (secundario) |
| c14 | 25-4-2024 | Prensa | TPM | 70 | **60%** | lanacion 25-4-2024; bloomberglinea | INFERIDO (secundario) |
| c15 | 2-5-2024 | Prensa | TPM | 60 | **50%** | losandes / bloomberglinea 2-5-2024 | INFERIDO (secundario) |
| c16 | 14/15-5-2024 | Nota de prensa / IEF | TPM | 50 | **40%**. Desde el 15-5 se eliminan los BIDs automáticos y empieza el traspaso de pases a LECAP del Tesoro (desde el 20-5, $8,6 billones). La A 8058 (4-7-2024) excluye de los límites al sector público las LECAP compradas en el secundario, hasta la caída de pases desde el 15-5. | ief0124; nota del 23-7-2024 | INFERIDO (oficial) |
| c17 | jul-2024 | Notas de prensa | **Rescisión de puts (1ª)** | | Propuesta del 16-7-2024 por hasta $17,7 billones; se rescinden **$13,17 billones** (cerca del 78%). La A 8063 (15-7-2024) excluye de los límites al sector público los títulos con opciones rescindidas. Para empujar la rescisión, los pases activos bajaron (48% al 23-7-2024). | bcra noticias; A8063 (IEF) | INFERIDO (oficial) |
| c18 | **22-7-2024** | **A 8060** (11-7-2024), A 8061 | **Fin de los pases pasivos; LEFI** | Pases pasivos 1 día 40% | Se suspenden los pases pasivos en la rueda BCRA. Las entidades compran **LEFI** (Tesoro, hasta 1 año, capitalizan la TPM) con el excedente de su cuenta corriente sobre una base que informan. El BCRA las recompra a valor técnico (ventanas de 15 a 17 h y de 18:30 a 20:30). Solo operan entre bancos y BCRA. Fuera de los límites al sector público y **no integran encaje** (A 8061). TPM = tasa de LEFI 40%. Pases activos 48%. | A8060.pdf; nota del 11-7-2024 | VERIFICADO |
| c19 | 1-11-2024 | Prensa | TPM (LEFI) | 40 | **35%** | infobae 1-11-2024 | INFERIDO (secundario) |
| c20 | 6-12-2024 | IMM dic-2024 | TPM y pases activos | 35 / 40 | TPM **32%**; pases activos **36%** | informe-monetario-mensual-dic-24.pdf | INFERIDO (oficial) |
| c21 | 30/31-1-2025 | Prensa | TPM | 32 | **29%** (antes del crawling del 1%) | bloomberglinea | INFERIDO (secundario) |
| c22 | 9 a 10-6-2025 | Prensa / nota de prensa | Anuncio del fin de LEFI y **rescisión del saldo de puts** | Saldo $5,9 billones | El 10-6-2025 se rescinde el 100% del saldo ($5,9 billones; el BCRA paga $0,023 billones) y desaparecen los puts. | bcra noticias rescisión saldo pendiente | VERIFICADO (nota de prensa) |
| c23 | **10-7-2025** | IMM jul-2025 | **Fin de las LEFI** | LEFI a la TPM (29%) | El BCRA deja de ofrecer LEFI. El stock de LEFI del BCRA se canjea por LECAP/BONCAP. Ya no hay una TPM formal: el BCRA actúa con operaciones de mercado abierto, repo y simultáneas. La A 8286 (24-7-2025) aplica a los pases pasivos el encaje de cauciones (cruce). Volatilidad de corto plazo: en el gráfico del IMM, caución 1 día ~31% y vista remunerada ~27%. | informe-monetario-mensual-jul-25.pdf | INFERIDO (oficial) |
| c24 | 13-8-2025 | **Com. B 13032** (según Bloomberg) | **Ventanilla de liquidez: pases activos a 1 día** | | Se ofrecen en el mercado REPO de SIOPEL (17 a 17:30 h). Tasa = promedio REPO del día + 2 pp. Colateral: títulos en pesos con más de 60 días de vida, comprados en licitación primaria. Tope de 5% de la RPC por entidad. | bloomberglinea | INFERIDO (secundario; no se leyó la B 13032) |
| c25 | 15-12-2025 (rige desde 1-1-2026) | Nota de prensa "Fase de re-monetización 2026" | Marco 2026 | | OMA con LECAP; **repos pasivos diarios con entidades** a una tasa que fija el BCRA con referencia en el secundario de LECAP; pases activos (ventanilla) con premio sobre la LECAP corta; repos negociados en horario de mercado, **sin barrido automático**; bandas ajustadas por inflación (T-2). | bcra.gob.ar/noticias/profundizacion-del-esquema... | VERIFICADO (nota de prensa) |
| c26 | oct-2026 | IPOM 2026-T3 | Tasas de corto plazo | | Caución 1 día ~20,1% TNA y adelantos ~24,5% al 23-10-2026. Licitaciones del Tesoro a tasa fija ~29% TEA. | informe-politica-monetaria-2026-T3.pdf | INFERIDO (oficial) |

**NOCOM / NOTALIQ.** Las NOCOM aparecen en el Informe sobre Bancos como componente de liquidez entre oct-2018 y abr-2020, y la A 7473 (22-3-2022) restringe la suscripción de NOCOM a 30 días con billetes de "buen uso" (Normativa0322). No se encontró el detalle de creación y tasas de la NOTALIQ (hueco).

---

## (d) Proveedores de servicios de pago (PSP) y remuneración de saldos de billeteras

| # | Norma | Emisión | Vigencia | Regla antes | Regla después | Consid. | Link | Estado |
|---|---|---|---|---|---|---|---|---|
| d1 | **A 6859** | 9-1-2020 | Operativa a más tardar el 31-1-2020 | Sin régimen específico | Reglamenta los PSP. **100% de los fondos de clientes en cuentas a la vista en pesos en entidades del país**, disponibles de inmediato e identificados por cliente. A pedido expreso del cliente pueden ir a **fondos comunes de dinero** (débito de la cuenta de pago, información por separado). Cuenta operativa separada. Sanciones de los arts. 41 y 42 LEF. | No | A6859.pdf | VERIFICADO |
| d2 | **A 6885** | 30-1-2020 | 31-1-2020 (registro desde el 1-3-2020) | | Normas "PSP que ofrecen cuentas de pago" (PSPCP): define la cuenta de pago, repite el 100% a la vista y la opción FCI, y obliga a **leyendas**: el PSP solo presta servicios de pago y no es entidad financiera; los fondos **no son depósitos** ni tienen su garantía. Crea el registro. | No | A6885.pdf | VERIFICADO |
| d3 | A 7429 (Efectivo Mínimo) | 30-12-2021 | 1-1-2022 | Encaje de vista general | **Encaje del 100%** sobre las cuentas donde los PSPCP depositan fondos de clientes. Desde la A 7611 (22-9-2022), hasta 45 pp integrables con BONTE 2027. Esto le quita al banco el margen de esos fondos y explica el arbitraje "billetera → FCI MM". | No | A7429.pdf | VERIFICADO por `bcra_encajes.md` |
| d4 | A 7495 | 27-4-2022 | 28-4-2022 | | Nuevo TO "Proveedores de servicios de pago" (sección 4 para PSPCP: 4.1 fondos, 4.2 transparencia, 4.3 transferencias, CVU). Sin cambios de fondo en custodia ni remuneración. | No | A7495.pdf | VERIFICADO |
| d5 | A 7593 | 1-9-2022 | | | Extiende las normas de protección al usuario a los PSP (cuentas de pago, iniciación, billeteras) | No | | INFERIDO (oficial: IIF) |
| d6 | A 7759 | 4-5-2023 | | | Los PSPCP no pueden operar ni ofrecer criptoactivos no regulados (hoy pto. 4.6) | No | | INFERIDO (oficial: IIF) |
| d7 | **A 7825** | 24-8-2023 | 25-8-2023 | Remuneración de la cuenta del PSP sin regla | La retribución que cobre el PSPCP por los saldos en pesos de las cuentas donde deposita fondos de clientes "**deberá ser trasladada totalmente a esos clientes**" (100%). | No | A7825.pdf | VERIFICADO |
| d8 | **A 8038** | 6-6-2024 | 7-6-2024 | Traslado obligatorio del 100% (A 7825) | "Dejar sin efecto las disposiciones divulgadas por la Comunicación A 7825": **desaparece la obligación de trasladar**. El PSP puede quedarse con la remuneración del banco. **No se encontró ninguna norma que prohíba al PSP remunerar** a sus clientes; el canal de rendimiento es el FCI MM (opción del 4.1.2). | No | A8038.pdf | VERIFICADO |
| d9 | A 7969 | 22-2-2024 | 23-2-2024 | | Comisiones: entidades y PSPCP deben informarlas al BCRA antes de aplicarlas. Cajas de ahorro para menores (tope de 3 SMVM). | No | | INFERIDO (oficial) |
| d10 | A 8144 | 5-12-2024 | | | Entidades y PSP no pueden prestar servicios de pago a comercios en la base de contribuyentes no confiables de ARCA | No | | INFERIDO (oficial) |
| d11 | A 8181 | 16-1-2025 | | | Caja de ahorros para menores: habilita débitos para suscribir FCI MM (cruce: canal FCI para menores; antecedente A 7849, 28-9-2023, desde los 13 años) | No | | INFERIDO (oficial) |
| d12 | A 8398 | 5-2-2026 | | | Los requisitos de tecnología y seguridad de la información alcanzan a los PSP registrados | No | | INFERIDO (oficial: IEF 1-2026) |
| d13 | **A 8497** | 22-10-2026 | **1-11-2026** | Sin obligación de informar el rendimiento | Entidades y PSPCP que ofrezcan **fondos comunes de dinero** deben mostrar en todos sus medios digitales la **variación de la cuotaparte de los últimos 7 días como TNA neta de honorarios**, con datos del fondo y clase, junto a la opción de inversión. Las interfaces de terceros (PSPCP como servicio) deben mostrar la denominación del PSP proveedor en la pantalla del saldo. | No | A8497.pdf | VERIFICADO |
| d14 | A 8505 | 4-11-2026 | 1-11-2026 | | Actualiza el TO de PSP por la A 8497 (4.2.2 y 4.5.3). Confirma 100% a la vista, opción FCI, leyendas y la prohibición cripto (4.6). | No | A8505.pdf | VERIFICADO |
| d15 | A 8472 | 3-9-2026 | | | Redefine "empresas de cobranza extrabancaria" dentro de PSP. **No toca la custodia ni la remuneración de los fondos.** | No | A8472.pdf | VERIFICADO (no relevante) |

**Interoperabilidad.** Transferencias 3.0, QR y DEBIN/"pull" (A 7514 de may-2022, A 7841, A 7905, A 7942) no cambian **dónde** están los fondos: siguen 100% a la vista en bancos, o en FCI a pedido del cliente. Por eso no se tabulan.

**Hoy (dic-2026).** Los fondos de clientes del PSPCP están 100% en vista en pesos en bancos (encaje del 100%, parte integrable con títulos) o en FCI de dinero por instrucción expresa. No hay obligación de trasladar intereses (desde 7-6-2024). Desde el 1-11-2026 hay que informar el rendimiento a 7 días del FCI.

---

## (e) Otras restricciones que cambian el atractivo relativo de los instrumentos

| # | Norma | Emisión | Vigencia | Instrumento | Regla | Link | Estado |
|---|---|---|---|---|---|---|---|
| e1 | A 6978 | 16-4-2020 | 17-4-2020 | Cauciones bursátiles | Las entidades **no pueden** operar cauciones tomadoras ni colocadoras | A6978.pdf | VERIFICADO por `bcra_encajes.md` |
| e2 | A 7027 / A 7078 / A 7160 / A 7432 | 2020-2022 | | Posición de LELIQ por entidad | Atada a los PF captados (+18%, +13%); prohibición si los PF son < 10% de los depósitos; tope igual al saldo de PF del SPNF (ene-2022). Liga el retorno del activo libre de riesgo a la captación a plazo. | ver (a) y (c) | VERIFICADO |
| e3 | A 7683 | 26-1-2023 | | Cauciones tomadoras de bancos | Habilitadas (compiten con los FCI MM como colocadores) | | INFERIDO (oficial) |
| e4 | A 7921 | dic-2023 | | Títulos con put del BCRA | Excluidos de los límites de financiamiento al sector público | | INFERIDO (oficial) |
| e5 | A 8058 / A 8061 / A 8063 | 4, 11 y 15-7-2024 | | LECAP del secundario, LEFI, títulos con puts rescindidos | **Excluidos de los límites de financiamiento al sector público** (las LECAP hasta la caída de pases). Las LEFI no integran encaje. | ief0224 | INFERIDO (oficial) |
| e6 | A 8119 | 17-10-2024 | 18-10-2024 | Cauciones colocadoras de bancos | Habilitadas en pesos | | VERIFICADO por `bcra_encajes.md` |
| e7 | A 8199 | 13-2-2025 | | LCR / FALAC | Aforo del 10% a títulos públicos nacionales e instrumentos del BCRA | | INFERIDO (oficial) |
| e8 | A 8269 | 3-7-2025 | | LCR | Entradas por saldos de tarjetas | | INFERIDO (oficial) |
| e9 | A 8445 | 4-6-2026 | | LCR / NSFR | El alcance queda limitado a D-SIB y a filiales o sucursales de G-SIB | | INFERIDO (oficial) |
| e10 | A 8198 | 13-2-2025 | | Tenencia de FCI por bancos | Pueden tener cuotapartes de FCI cerrados de créditos (tratamiento de fideicomiso) | | INFERIDO (oficial) |
| e11 | A 8311 / A 8325 / A 8360 | ago a dic-2025 | | Posición global en ME | PGN negativa diaria desde el 1-12-2025 (tope del 30% de la RPC), entre otros | | INFERIDO (oficial) |
| e12 | t-ctacte (pto. 2.3.1) | vigente (versión A 7969, 23-2-2024) | | **Interés en cuenta corriente** | **No está prohibido**: "Podrán reconocerse" intereses sobre saldos acreedores, en las condiciones que pacten las partes (tasa nominal y efectiva informadas). No distingue PH de PJ. No se identificó la norma 2019-2026 que haya cambiado este punto. | Texord/t-ctacte.pdf | VERIFICADO (TO) |
| e13 | t-depaho (pto. 3.4.7) | vigente | | Cuenta corriente especial de PJ | Remunerable a tasa libre | Texord/t-depaho.pdf | VERIFICADO (TO) |

---

## Huecos no cerrados

1. **Primarias no leídas por falta de cupo de WebFetch:** A 7474, A 7491, A 7512, A 7527, A 7561, A 7726, A 7745, A 7767, A 7822, A 7862 (niveles 2022-2023 tomados de anexos oficiales). También A 7683, A 7921, A 8058, A 8061, A 8063, A 8189, A 8059 (para confirmar qué regula) y la Com. B 13032.
2. **Tramo (ii) de la tasa mínima entre jun-2020 y oct-2020** (A 7078 no lo modifica; se supone 79%). Falta la tasa mínima para PJ y "resto" en mar y abr-2023 (A 7726, A 7745).
3. (Cerrado) A 7922: el 110% rige para ambos tramos (verificado en el anexo).
4. **Cronología exacta de LELIQ/TPM dic-2019 a mar-2020** (de 63% a 38%) y de los **pases pasivos 2020-2023** (1 y 7 días; FCI): solo hay promedios mensuales y notas sueltas. Fuente sugerida: series "Tasas de política monetaria" del BCRA (catálogo de datos "operaciones de pases pasivos y activos") o comunicados P de cada fecha.
5. **Fin de los pases del BCRA con FCI (A 7579):** seguían en mar-2024 (68% a 3 días). Se supone que terminaron con la suspensión de pases del 22-7-2024, pero no está verificado.
6. **Creación de los puts del BCRA** (norma de 2022) y tasas de pases activos 2020-2024: no barridos.
7. **NOTALIQ:** no se encontró su creación ni sus tasas.
8. **Marco 2026:** fecha y tasa de inicio de los "repos pasivos diarios con entidades" anunciados para 2026; nivel de la ventanilla; si hubo Comunicaciones A o B específicas.
9. **Topes de financiamiento al sector público y de tenencia de títulos** (Sección 9 de "Financiamiento al sector público no financiero"): no se barrió su historial más allá de las exclusiones listadas.
10. **Exposición de bancos a FCI** (tenencia de cuotapartes de FCI MM): no se encontró una norma 2019-2026 que fije un tope específico.
11. **2021:** no se leyeron los Normativa mensuales de feb a dic-2021 (solo ene-2021). No se esperan cambios de tasa mínima (LELIQ fija en 38%), pero falta confirmarlo.

## Fuentes principales consultadas

- Comunicaciones A (VERIFICADO): 6859, 6871, 6885, 6980, 7000, 7018, 7027, 7078, 7139, 7160, 7432, 7495, 7577, 7579, 7585, 7605, 7751, 7825, 7922, 7929, 7968 (para descartarla), 7978, 8038, 8060, 8246, 8472, 8497, 8505.
- Textos ordenados: t-depinv, t-snp-psp, t-depaho, t-ctacte.
- Anexos normativos oficiales: IIF 1S-2022, 2S-2022, 1S-2023, 2S-2023; IEF 1-2024, 2-2024, 1-2025, 2-2025, 1-2026; Normativa 0520, 0920, 1120, 1220, 0121, 0122, 0322, 0422, 1022, 1222, 0123, 0324, 0724; Bol0820, Bol1120.
- Notas de prensa BCRA: 11-8-2022, 18-12-2023, 11-7-2024, 23-7-2024, 10-6-2025, 15-12-2025. IMM dic-2024 y jul-2025; IPOM 2026-T3; Infopases 15-3-2024.
- Secundarias: Bloomberg Línea (26-1-2023, 13-8-2025), Ámbito (26-1-2023), y títulos de búsqueda para los recortes de tasa de 2024 y 2025.
