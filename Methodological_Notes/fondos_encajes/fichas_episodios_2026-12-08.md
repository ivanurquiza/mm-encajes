# Tres episodios de encaje sobre la vista de los FCI MM: qué se puede comparar

Fichas para elegir dónde concentrar el esfuerzo, 8-dic-2026. Cada ficha cita la norma, describe qué se compara y qué otra razón daría la misma diferencia, y cierra con un veredicto. Los números salen de la cartera semanal de la CNV (`carteras_ancha`, `carteras_lineas`), del panel diario de fondos (`panel_fondo_dia`) y de los balances del BCRA (`balances_bancos`). Código en `Code/analysis/fichas_episodios/`.

Sobre la verificación. Los textos de las normas se leyeron a través de una herramienta que abre el PDF oficial y devuelve citas cortas, no la transcripción completa; las citas de abajo son literales pero parciales. Marco con "inferido" lo que es lectura nuestra y no está en la fuente.

Antes de las fichas, una observación que cambia la lectura de los episodios de 2025. Los adicionales de la A 8302 (5 p.p. al Grupo A) y de la A 8306 (3,5 p.p. a todos, el que retira la A 8355) podían integrarse con títulos públicos en pesos comprados en licitación primaria. Un encaje integrable con un activo que rinde no es un impuesto equivalente a la alícuota por la tasa: su costo para el banco es la diferencia entre lo que le rendía el uso alternativo de esa liquidez y lo que rinde el título. Es probable que ese costo sea bajo (inferido; no medimos el diferencial). El escalón de abril de 2024, en cambio, se integraba en efectivo en la cuenta corriente en el BCRA, según el Informe Monetario Mensual de mayo de 2024. Es el único de los tres con un primer estadio que, a priori, tiene que ser grande.

---

## Ficha 1. Abril de 2024: el 10% sobre la vista de los FCI MM

**Norma.** Comunicación A 7988, del 11-4-2024, vigente desde el 15-4-2024. Sustituye el punto 1.3.13 de Efectivo Mínimo: "1.3.13. Depósitos en pesos a la vista que constituyan el haber de fondos comunes de inversión de mercado de dinero", con 10% tanto para el Grupo A y los G-SIB como para el resto. Anuncio y vigencia separados por dos días hábiles.

**Instrumento y bancos.** Solo la vista de los FCI MM, en todos los bancos por igual. El plazo fijo y la caución no cambian ese día. El 15-5-2024 (A 8000) la vista pasa a 15% y la caución tomadora de los bancos queda alcanzada con la misma alícuota.

**Qué se compara.** Fondos con distinta proporción de la cartera en vista antes del anuncio. Con las últimas cuatro carteras anteriores al 11-4 hay 57 fondos; la vista va de 38% (p25) a 64% (p75), con mediana de 47%. La variación de corte transversal es amplia.

**Datos.** Cartera semanal (exposición), rendimiento bruto diario por fondo (outcome), honorarios y flujos diarios. La tasa revelada de la vista cubre 61 fondos desde ene-2024.

**Cambios cercanos.** Fin de la tasa mínima de plazo fijo y baja de TPM de 100 a 80 (12-3); fin de los pases del BCRA con FCI, que barrían el saldo a la vista (18-3); baja de TPM de 80 a 70 (11-4, el mismo día del anuncio) y de 70 a 60 (25-4); A 8000 el 15-5.

**Qué otra razón daría la misma diferencia.** La vista es el activo del fondo que reprecia más rápido con la tasa de política. Un fondo con más vista baja su rendimiento más que otro con plazos fijos cada vez que baja la TPM, haya o no encaje. Eso es lo que Martín llama la respuesta habitual, y en estos datos se ve con claridad. Regresando, día por día, el cambio del rendimiento bruto de cada fondo sobre su proporción en vista (exposición fija previa, 55 fondos), el coeficiente es -2,9 el día de la baja del 11-4 y -3,3 el del 25-4. El 15-4, sin cambio de TPM, es -1,9 (error estándar 0,96). En los 108 días sin evento entre febrero y julio el coeficiente tiene un desvío de 1,3 y su percentil 5 es -1,8. Es decir: el 15-4 está en la cola, pero no lejos del ruido, y es menor que la respuesta a una baja de 10 p.p. de la TPM. Un detalle que pesa: el 15-4 cae dos días hábiles después de la baja del 11-4, y parte del rezago de esa baja puede estar en el coeficiente del 15-4. La otra amenaza es la reasignación de marzo: la vista de cada fondo antes de abril estaba en transición (la correlación entre la vista previa al 12-3 y la previa al 11-4 es 0,62, con una caída mediana de 7 p.p.), así que la exposición medida en abril ya responde a la salida de los pases.

**Veredicto.** Viable con condición. La comparación sirve con ventanas de uno a tres días alrededor del 15-4 y descontando explícitamente la respuesta habitual a la TPM, estimada en las bajas de TPM sin cambio de encaje (12-3, 11-4, 25-4, 14-5 y las de la segunda mitad de 2024). Abril y mayo completos solo identifican el efecto conjunto. El outcome natural es la tasa y el rendimiento; para cartera y flujos la ventana corta no alcanza y la larga está contaminada.

---

## Ficha 2. Grupo A contra el resto de los bancos (A 8302 y su vencimiento)

**Norma.** Comunicación A 8302, del 14-8-2025, punto 4: entre el 19-8-2025 y el 28-11-2025 se incrementan 5 p.p. las exigencias sobre la vista (puntos 1.3.1.1, 1.3.2.1 y 1.3.3.1) y sobre el haber de FCI MM, pases pasivos, cauciones tomadoras e inversiones con cancelación anticipada, para entidades del Grupo A y sucursales o subsidiarias de G-SIB fuera de ese grupo. El adicional "puede integrarse" con títulos públicos del Tesoro adquiridos en licitaciones especiales. La A 8355 (20-11-2025) "extiende hasta el 31/03/26 la tasa de exigencia adicional de 5 p.p.". El 1-4-2026 vence sin renovarse (fuente: prensa y texto ordenado al 29-5-2026).

**Instrumentos y bancos.** Vista, FCI MM, pases, cauciones y precancelables, solo en el Grupo A. El plazo fijo tradicional no cambia. El Grupo A se reclasifica el 1-1-2026 con un criterio nuevo (A 8364: activos y depósitos, umbral de 1% del sistema), entre la entrada y la salida del adicional.

**Qué se compara.** La idea era comparar fondos según cuánto de su vista estaba en bancos del Grupo A. La cartera CNV no abre la vista por banco. Lo único que la abre son los estados contables, una foto por año.

**Lo que encontramos.** El obstáculo es el que señalaba Martín: no hay una medida de la vista de cada fondo por grupo de bancos con fecha cercana a los cambios. Revisé la sección de estados contables de la ficha CNV de los 61 fondos con cartera en 2025. Casi todos son anuales y cierran el 31 de diciembre. Para la entrada del 19-8-2025, la foto previa más cercana es el cierre de diciembre de 2024 (ocho meses antes) para la mayoría; solo 7 fondos cierran entre febrero y agosto de 2025, con 35% del patrimonio, y eso se explica casi todo por Fima Premium y Mercado Fondo, que cierran en marzo. Para el vencimiento del 1-4-2026, 49 fondos (74% del patrimonio) tienen cierre al 31-12-2025 y 6 (23%) cierran en febrero o marzo de 2026, entre ellos Fima Premium el 31-3-2026, la víspera exacta. El problema es que la foto de diciembre de 2025 se toma con el adicional vigente, así que la distribución por banco ya puede responder a él. De los estados que leímos (Fima, FBA y Mercado Fondo, 2023-2024) la vista aparece abierta por banco; los de 2025 y 2026 no están bajados ni leídos, así que no sé cuántos la abren. Como dato complementario, y sin que reemplace a la vista, la distribución de los plazos fijos por banco tampoco sugiere mucha variación: la mediana de los fondos tiene 97% de sus plazos fijos en el Grupo A y los fondos con menos de 70% suman 2,9% del patrimonio. Por último, en el panel diario la ventana del 1-4-2026 no es limpia: coincide con un cierre de trimestre, y en los días 31-3 y 1-4 el coeficiente de la vista sobre el cambio de rendimiento es -5,0 y +6,9, con errores estándar de 4, el doble del ruido de un día normal. Ese patrón se ve también, más chico, en otros fines de mes.

**Qué otra razón daría la misma diferencia.** Del lado fondo, cualquier diferencia entre fondos con más y menos vista en el Grupo A se confundiría con la respuesta de la vista en general: con la aproximación por plazos fijos, las dos exposiciones tienen correlación de 0,8. Del lado banco, el Grupo A difiere del resto en tamaño, en su participación en las licitaciones del Tesoro (que es lo que le permitía integrar el adicional con títulos) y en su peso en el mercado de caución; cualquier shock a esas dimensiones alrededor del 19-8 o del 1-4 da la misma diferencia. La entrada, además, cae en la semana del fin de las LEFI y de la volatilidad de tasas de agosto.

**Veredicto.** No viable del lado fondo con datos públicos. Viable del lado banco solo con la tasa de la vista remunerada por entidad (SISCEN-0002, cuenta 418, código 32), que hay que pedir al BCRA. Con ese dato la comparación es una triple diferencia limpia: vista contra plazo fijo, Grupo A contra resto, antes y después del 1-4-2026. Mientras no llegue, lo dejaría como pedido de datos y no como episodio.

---

## Ficha 3. Diciembre de 2025: A 8355 y el tope de 20% en cauciones

**Normas.** Comunicación A 8355, del 20-11-2025, vigente desde el 1-12-2025: deja sin efecto "la tasa de exigencia adicional de 3,5 puntos porcentuales (p.p.) e integración en títulos públicos" sobre vista, judiciales a la vista, inversiones con cancelación anticipada, pases pasivos, cauciones tomadoras y el haber de los FCI MM. El plazo fijo tradicional conserva los 3,5 p.p. de la A 8306. Mismo día, RG CNV 1092 (BO 28-11-2025): "Los Fondos Comunes de Dinero podrán invertir hasta el VEINTE POR CIENTO (20%) del patrimonio neto del fondo en cauciones", vigente "el 1º de diciembre de 2025", sin plazo de adecuación. Los considerandos citan una nota del BCRA del 26-11-2025.

**Instrumentos y bancos.** Del lado del encaje: vista, precancelables y caución tomadora en todos los bancos, en dirección opuesta a los escalones anteriores (el encaje baja). Del lado CNV: la cantidad que cada fondo puede tener en caución.

**Qué se compara.** Dos exposiciones fijas previas al 20-11: la proporción en vista (encaje) y el exceso de caución sobre 20% (tope). Con las últimas cuatro carteras hay 61 fondos. La caución mediana era 19%; 29 fondos superaban el 20%, con 58% del patrimonio de la industria. El exceso mediano entre los que superaban era de unos 10 p.p. y el máximo 24.

**El número que decide.** La correlación entre fondos de la vista y el exceso de caución es -0,29 (Pearson), -0,30 (Spearman) y -0,48 ponderando por patrimonio. El exceso explica 9% de la varianza de la vista. Las dos exposiciones se separan razonablemente en el corte transversal, aunque con 61 fondos y la mitad del patrimonio concentrado en pocos fondos grandes la precisión va a ser limitada. La restricción se cumplió de inmediato: en las carteras del 1 al 19 de diciembre ningún fondo supera 20,5% en caución, y la vista mediana sube de 31% a 38%.

**Qué otra razón daría la misma diferencia.** Tres. Primero, la plata que sale de la caución entra a la vista: la cartera, que es un outcome, está mecánicamente contaminada por el tope en los fondos con exceso, así que para composición hay que controlar por el exceso y no basta con efectos fijos de fecha. Segundo, la A 8355 también baja el encaje de la caución tomadora de los bancos, de modo que la tasa de caución, y con ella el rendimiento de los fondos con mucha caución, se mueve por la misma norma; la exposición a caución carga dos tratamientos. Tercero, el precancelable: la A 8355 también lo alcanza y la CNV no lo distingue del plazo fijo tradicional, así que la parte "plazo fijo" de cada fondo mezcla instrumentos tratados y no tratados en proporciones que no vemos. A esto se suma que el escalón era integrable con títulos, lo que achica el primer estadio, y que el 1-1-2026 arranca el nuevo esquema de absorción del BCRA y la reclasificación de grupos.

**Veredicto.** Viable con condición, y más débil que abril de 2024. Sirve para el rendimiento con ventanas cortas alrededor del 1-12, con las dos exposiciones en la misma regresión. No sirve para composición de cartera sin un modelo del traspaso caución a vista. La parte de precancelables queda sin observar salvo que los estados contables la abran (Fima Premium lo hace).

---

## Lo que surge de las tres fichas

El 15-4-2024 es el único episodio con un encaje integrado en efectivo, anunciado y aplicado a todos los bancos sin otra norma de encaje en la misma semana, y con variación amplia en la exposición de los fondos. Su problema es identificable y medible: la respuesta habitual de la vista a la TPM, que en este período es del mismo orden que el efecto que buscamos. Diciembre de 2025 es un segundo episodio posible para rendimiento, en dirección contraria, si se acepta un primer estadio chico. El Grupo A no da variación entre fondos y solo sirve del lado banco con el pedido al BCRA.
