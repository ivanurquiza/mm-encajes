# Qué tasa usar para la vista remunerada de los FCI MM

Memo, 5-dic-2026. Pregunta de Martín: cuánto del encaje sobre la vista de los FCI MM (0 a 10% el 15-abr-2024, 15% el 15-may-2024, 20% el 1-nov-2024) se trasladó a la tasa que los bancos pagan a los fondos. No tenemos la tasa banco por fondo. Este memo ordena los candidatos y prueba el que parecía más prometedor. Código en `Code/analysis/tasa_vista/`, salidas en `Code/output/tasa_vista/`.

## Resumen

La mejor medida disponible no es bancaria sino del fondo: la tasa de la vista que se despeja del rendimiento bruto diario de cada fondo, dados los pesos de la cartera CNV y las tasas de mercado de los otros activos. Varía por fondo y por día, cubre 61 fondos entre ene-2024 y sep-2025 y reproduce la serie agregada del BCRA (1196) con una correlación de 0,99 en niveles entre mar y jun de 2024 sin haberla usado para estimarla. Sirve para el diseño de fondos tratados y para medir el traslado con ventanas de un día. No identifica la tasa de cada banco. Para el lado banco el único dato con variación por entidad que encontramos son los intereses a cobrar por banco que algunos fondos detallan en sus estados contables; es una foto por fecha de cierre, pero en Fima Premium al 31-mar-2024 agrega a 78,0% contra 76,9% de la serie 1196 en marzo.

## 1. Lo que dice la fuente primaria sobre el encaje

El Informe Monetario Mensual de abril de 2024 atribuye parte de la caída de pasivos remunerados del BCRA al encaje sobre la vista de los FCI MM, "ya que las entidades desarmaron pases pasivos para cumplir con la normativa". El de mayo, al describir la A 8000, aclara que la integración "se debe realizar con depósito en las cuentas corrientes de las entidades financieras abiertas en el BCRA". Es decir, el encaje se integra con efectivo que no rinde y su contrapartida fue el pase pasivo que sí rendía la tasa de política.

Eso da un benchmark de traslado completo. Si el banco colocaba el marginal de la vista en pases a la TPM, una exigencia e le cuesta e por TPM en tasa: 0,10 × 70 = 7 p.p. el 15-abr y 0,05 × 40 = 2 p.p. adicionales el 15-may. Esto es inferencia nuestra y es una cota superior: si el banco tenía otro uso marginal de la liquidez, o si compensa con margen, el costo efectivo es menor.

Dos confusores que no hay que perder de vista. La A 8000 aplicó el mismo 15% a las cauciones bursátiles pasivas de los bancos hasta 29 días (lo dice el mismo informe), así que el 15-may también movió el mercado de caución, que es la alternativa directa del fondo. Y el 11-mar-2024 el BCRA eliminó la tasa mínima del plazo fijo, así que cualquier diferencial contra plazo fijo antes de esa fecha mide otra cosa (en la figura 2 se ve el salto de -20 a -3 p.p.).

## 2. Candidatos

| Candidato | Qué mide | Variación | Cobertura 2024 | Problemas | Uso |
|---|---|---|---|---|---|
| A. Tasa revelada por el fondo | tasa media que cobra el fondo por su vista, entre todos sus bancos | fondo × día | 61 fondos, diaria | error de pesos (cartera semanal), del devengamiento del PF y de la caución; se amplifica si la vista pesa poco | **principal** para fondos y para el traslado en ventanas cortas |
| B. Serie BCRA 1196 y diferencial 1196 menos 1191 | vista remunerada y PF nuevo de prestadores de servicios financieros, sistema | día | completa | un solo agregado; mezcla FCI MM con otras PSF no tratadas | **validación** y serie de tiempo agregada |
| C. Intereses a cobrar por banco en EECC | interés devengado y no acreditado sobre saldo de cierre, por banco | banco × fecha de cierre | Fima 31-mar-2024 (pre); falta post | una fecha por fondo; saldo de cierre y no promedio; pocos fondos lo abren | **única vía a banco** con lo público; vale juntar más EECC |
| D. Balances: 521062 sobre 311712+311724 | interés pagado por cuentas corrientes remuneradas sobre su stock | banco × mes | completa | mezcla fondos con otras personas jurídicas; Galicia, Provincia y Patagonia imputan en otra partida (tasa cero); Nación da 140 a 190% | **control**, no outcome |
| E. SISCEN-0002 cuenta 418 código 32 por entidad | lo que pide el diseño | banco × día | sólo con pedido al BCRA | no público | pedirlo |
| F. Prensa, tarifarios, CAFCI | | | | no encontramos tasas por banco pagadas a fondos | descartado |

## 3. Candidato A: cómo se construye

El rendimiento bruto diario del fondo (VCP neto más honorarios, `tna_bruta` del panel) es el promedio ponderado de lo que devenga cada activo:

y_ft = wv_f rv_ft + wpf_f rpf_ft + wc_f rc_t + u_ft

Los pesos salen de la última cartera CNV disponible (tolerancia de 10 días). El plazo fijo devenga la tasa pactada al constituirse, así que rpf se aproxima con el promedio de la tasa de PF de PSF (serie 1191) en los 30 días previos; con 45 días los resultados no cambian en lo sustantivo. La caución se trata de dos formas: con la serie de pases entre terceros a 1 día (150) como proxy, o estimándola en el corte transversal de cada día junto con la vista media; en la segunda el residuo de cada fondo se carga a su vista. Los pases colocadores (BYMA, MAE) cuentan como caución. Se excluyen fondos con más de 3% en títulos, UVA o cuotapartes, y fondos con menos de 15% en vista.

Un detalle de alineación que importa para ventanas cortas: el VCP de la fecha t devenga la tasa del día hábil anterior. En Fima Premium el rendimiento bruto pasa de 72,2% a 66,7% en el VCP del 12-abr (devengamiento del 11-abr, día del recorte de TPM) y de 66,0% a 62,7% en el del 16-abr (devengamiento del 15-abr, primer día del encaje). Las series del BCRA se fechan por el día en que se pacta la tasa, así que se emparejan con la fecha de devengamiento.

**Validación.** La mediana entre fondos de la tasa revelada (versión con caución estimada) tiene correlación 0,99 con la serie 1196 entre el 12-mar y el 30-jun de 2024, diferencia media de -0,3 p.p. y error absoluto medio de 2,0 p.p. (figura 1). En primeras diferencias diarias la correlación es 0,67. Nada en la construcción usa la 1196, así que el ajuste no es mecánico. La versión con la serie 150 como caución sobreestima la vista en mayo (unos 3 p.p.), lo que sugiere que la serie 150 no es una buena caución colocadora para los fondos después del 15-may.

## 4. Resultado: el 15 de abril de 2024

La ventana limpia es un día hábil a cada lado del 15-abr: la TPM bajó el 11-abr y volvió a bajar el 25-abr, y el PF nuevo ya había ajustado el 12-abr (66,4% el 11, 62,7% el 12, 62,6% el 15).

| Ventana 12-abr a 15-abr-2024 | Cambio (p.p.) |
|---|---|
| Vista PSF, serie 1196 | -2,6 |
| PF PSF, serie 1191 | -0,1 |
| Vista menos PF, agregado | -2,5 |
| Vista menos PF, revelada por fondo, mediana (50 fondos) | -4,4 |
| Placebo: cambio de un día del diferencial agregado, desvío | 1,6 |

Con 2 o 3 días por lado los números son -1,3 y -2,4 (agregado) y -3,1 y -4,2 (mediana de fondos). La figura 3 muestra el cambio fondo por fondo contra el desvío de su propio cambio diario en jun a oct-2024: en 16 de 30 fondos medianos y grandes la caída supera 1,96 desvíos; ninguno sube significativamente salvo los dos más ruidosos, que la figura excluye.

Contra el benchmark de 7 p.p., la mediana de fondos implica un traslado cercano a 60% y el agregado cerca de 35%. La brecha entre ambos tiene una lectura que vale la pena chequear: la 1196 incluye prestadores de servicios financieros que no son FCI MM y no quedaron alcanzados por el encaje, así que la serie agregada diluye el tratamiento. Es inferencia; no sabemos qué parte de la 1196 son fondos.

Para el 15-may el diferencial agregado cae 3,8 p.p. en un día y la mediana de fondos 2,9, pero la TPM pasó de 50 a 40 el 14-may y el encaje a las cauciones pasivas de los bancos movió la alternativa del fondo. No lo usaría como evento sin otra estrategia. El 1-nov-2024 coincide con la baja de TPM de 40 a 35 y el diferencial agregado casi no se mueve (-0,3 p.p.). Ago-2025 tiene cambios enormes en el diferencial (de -6,8 y -16 p.p. con ventanas de 5 días), pero coincide con el fin de las LEFI y la volatilidad de tasas de ese mes; además nuestra fecha para el segundo escalón (15-ago) no está confirmada contra la norma.

## 5. Candidato C: intereses a cobrar por banco

Fima Premium (EECC al 31-mar-2024) lista en la Nota 2 el saldo de cada cuenta a la vista por banco y en la Nota 3 los intereses a cobrar por banco. Por ejemplo, la Nota 2 trae "CC $ Banco Frances 269.365.000.000" y la Nota 3 "Intereses CC $ BBVA 20.772.606.771". Si el banco acredita los intereses una vez por mes, el cociente anualizado aproxima la TNA de marzo de ese banco.

| Banco | Saldo (miles de MM $) | TNA implícita |
|---|---|---|
| Galicia (REM) | 429,4 | 67,1 |
| Provincia | 280,0 | 76,5 |
| BBVA | 269,4 | 90,8 |
| ICBC | 224,0 | 80,0 |
| Santander (REM) | 173,0 | 80,5 |
| Nación | 152,0 | 66,4 |
| Patagonia | 71,4 | 79,3 |
| Hipotecario | 49,0 | 81,5 |
| Ponderado | 1.790,2 | 78,0 |

Marzo-2024 tuvo dos tramos (89% hasta el 8-mar y 70% después en la 1196), así que el nivel de cada banco depende de cuándo se movió el saldo, y los bancos chicos dan valores sin sentido (Supervielle 175%) porque el saldo de cierre se alejó del promedio. Aun así, la dispersión entre los grandes (66 a 91%) es mucho mayor que el error que uno esperaría si todos pagaran lo mismo, y es llamativo que el banco del grupo, Galicia, sea de los que menos paga. Esto es lo único que encontramos con variación por banco. El fondo es diversificado: la vista de Fima está repartida en unos 20 bancos y Galicia es el 24%, así que la idea de "fondo cautivo igual a banco" no vale; FBA Renta Pesos al 31-dic-2024 también reparte su vista en 13 bancos. Mercado Fondo y FBA dan sólo el total de intereses a cobrar, no por banco.

Para que sirva al diseño hace falta una foto posterior. Los fondos cierran en distintos meses; juntar los EECC de todos los MM y quedarse con los que abren intereses por banco daría un panel banco × fecha de cierre, con fechas antes y después de abril-2024 según el fondo. No verificamos cuántos fondos abren ese detalle.

## 6. Recomendación

Para el lado fondo usar A, con la mediana de fondos y el agregado B como chequeo, y concentrar la identificación en el 15-abr-2024 con ventanas de uno a tres días; el resto de los escalones necesitan un diseño propio porque coinciden con cambios de TPM o con shocks a la caución. Para el lado banco no hay hoy una tasa pública con variación por entidad y frecuencia suficiente: lo que corresponde es pedir al BCRA la cuenta 418 código 32 del SISCEN-0002 por entidad (va al pedido de `comun/pedido_datos_bcra.md`) y, mientras tanto, armar el panel de intereses a cobrar de los EECC. D queda como control de nivel, no como outcome.

Lo que no resolvimos: la tasa revelada por fondo tiene error de medición que se carga todo en la vista, y es mayor en fondos con poca vista o mucha rotación de PF; la serie 150 no es la caución colocadora; y el traslado por fondo no se puede asignar a bancos sin pesos semanales de la vista por banco, que la CNV no publica.

## Figuras

- `Code/output/tasa_vista/fig1_niveles_2024.pdf`: TPM, PF y vista PSF del BCRA y tasa revelada por fondo, mar a jun 2024.
- `Code/output/tasa_vista/fig2_diferencial.pdf`: vista menos PF, agregado y por fondo, feb-2024 a sep-2025.
- `Code/output/tasa_vista/fig3_fondos_15abr.pdf`: cambio del diferencial por fondo el 15-abr-2024 con bandas de ±1,96 desvíos de días sin evento.

## Fuentes

- BCRA, API de estadísticas v4, series 7, 11, 150, 160, 1189 a 1192, 1196 (`Data/raw/bcra_tasas/`).
- BCRA, Informe Monetario Mensual, abril y mayo de 2024 (bcra.gob.ar, sección Publicaciones).
- Fima Premium, EECC al 31-03-2024, Notas 2 y 3; FBA Renta Pesos, EECC al 31-12-2024, Nota 4; Mercado Fondo, EECC al 31-12-2024, Anexo (en `Fintech-Dynamics/Data/raw/cnv_eecc/`).
