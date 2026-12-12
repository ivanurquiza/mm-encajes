# Episodios viables: primeros resultados

Nota de trabajo, 9-dic-2026. Sigue los pasos que propuso Martín para las opciones viables de las fichas del 8-dic. Código en `Code/analysis/episodios/` (01 a 06), salidas y figuras en `Code/output/episodios/`. Todo el análisis usa datos diarios del rendimiento por fondo (`panel_fondo_dia`) y la cartera semanal CNV; nada depende de la tasa revelada salvo la sección 4.

## 1. Exposición fija

`01_exposicion.py` arma, para cada episodio, la proporción previa en vista, plazo fijo y caución de cada fondo como promedio de las últimas cuatro carteras dentro de los 45 días anteriores al anuncio (11-4-2024 y 20-11-2025). Para diciembre agrega el exceso de caución sobre 20%. Las columnas se pegan al panel semanal en `panel_fondo_semana_exp.parquet`, sin tocar la base original. Abril: 57 fondos, vista p25/p50/p75 de 38, 47 y 64%. Diciembre: 61 fondos, 24, 30 y 42%.

## 2. Abril de 2024: el encaje y la respuesta habitual en el mismo modelo

El modelo, en primeras diferencias diarias del rendimiento bruto y fechado por día de devengamiento, es

Δy_it = a_i + d_t + Σ_{k=0..3} b_k v_i ΔTPM_{t-k} + Σ_e g_e v_i 1[t ∈ e] + u_it,

donde v_i es la vista previa (0 a 1), d_t absorbe todo lo común del día y cada evento e es el día de vigencia y el siguiente. Los b se identifican en las bajas de TPM sin cambio de encaje (11-4, 25-4, 2-5, 14-5 y 6-12-2024). Muestra: 55 fondos sin títulos, 183 días entre el 25-3 y el 20-12-2024.

**Respuesta habitual.** Los fondos con más vista reaccionan antes a la TPM, pero la diferencia se revierte en uno a tres días. La suma de los b es -0,06 p.p. por p.p. de TPM (error estándar agrupado por fondo 0,26). Con 5 o 10 rezagos da -0,06 y -0,15. Es decir, una baja de 10 p.p. no deja una diferencia persistente entre fondos con mucha y poca vista. El costo es que b se apoya en cinco episodios de TPM.

**Efecto del 15-4.** La suma de los coeficientes del 15 y el 16-4 es -4,5 p.p. (error estándar agrupado 1,6): un fondo con toda la cartera en vista pierde 4,5 p.p. de TNA más que uno sin vista. No cambia con 5 o 10 rezagos de TPM (-4,5 y -4,2). En la inferencia por aleatorización, que pone el par de días del evento en cada uno de los 137 días sin TPM ni encaje cercanos, el p es 0,007. Normalizado por el tamaño del shock (10% de alícuota por una TPM de 70%, 7 p.p. de costo máximo sobre la vista, integrado en efectivo), el traslado es 0,64. Para la diferencia intercuartil de exposición (26 p.p. de vista) equivale a unos 1,2 p.p. de TNA. El rendimiento neto de honorarios da lo mismo: los honorarios no se mueven en esos días.

**Dinámica (figura `fig_evento_abr24`).** Restando la respuesta habitual estimada, la diferencia acumulada llega a -4,2 p.p. el 16-4 y se queda entre -2,8 y -4,2 durante nueve días hábiles, en o por debajo del percentil 5 de las mismas sumas en días sin eventos (p unilateral entre 0,00 y 0,06). Desde el 29-4 vuelve a cero y en los primeros días de mayo salta a +4. No interpretaría esa reversión: coincide con el fin de mes, la baja del 2-5 y los primeros días hábiles del mes, que en 2024 son los más ruidosos de la serie (desvíos de 3 a 4 p.p. en el coeficiente diario). La tendencia previa también es ruidosa, con un día (8-4) fuera de la banda.

**15-5 y 1-11.** El 15-5 da -4,2 en la suma, pero el costo es de 2 p.p. y ese día también entró el encaje sobre la caución tomadora; el traslado implícito (2,1) es mayor que uno, lo que confirma que ese día mezcla tratamientos. El 1-11 da -0,8 (error estándar 1,3), sin poder para separar el encaje de la baja de TPM del mismo día.

## 3. Ventanas de tres meses (figura `fig_ventana_abr24`)

Tercil superior contra inferior de la vista previa, mediana entre fondos, panel balanceado. Lo que muestran: los rendimientos ya venían separados antes (los fondos con más vista rinden 3 a 5 p.p. menos desde enero), así que la comparación tiene que ser en diferencias y no en niveles; los flujos son ruidosos y no muestran un quiebre; y la cartera sí se mueve, pero no el 15-4 sino alrededor del 15-5: los fondos con más vista bajan de cerca de 68 a 54% en vista y suben el plazo fijo hasta igualar a los de baja exposición. Los honorarios del tercil alto saltan en mayo por subas puntuales (Goal Pesos, Adcap Ahorro Dinámico) y por faltantes en la mediana, no por un cambio general.

## 4. Sensibilidad de la tasa revelada (tabla `sensibilidad_tasa_vista.csv`)

Se repitió la construcción con tres series de plazo fijo (PSF, total a 30 días, BADLAR privados), cinco ventanas de devengamiento (tasa del día, 15, 30, 45 y 60 días) y dos tratamientos de la caución. La correlación en niveles con la serie 1196 es 0,97 a 0,99 en las 30 variantes: no discrimina, porque la tendencia común la domina. El nivel sí depende del supuesto: la diferencia media con la 1196 va de +11 a -5 p.p. El cambio del 12 al 15-4 es estable, entre -2,8 y -6,0 p.p. con centro cerca de -4,3. Conclusión: la tasa revelada sirve para cambios en ventanas cortas, no para niveles, y el parecido con el promedio del BCRA no valida su nivel.

## 5. Diciembre de 2025: no sirve como validación

Mismo modelo con la tasa de pases entre terceros como tasa general (no hay TPM formal desde jul-2025), la vista y la caución previas interactuadas con sus rezagos, y vista y exceso de caución interactuados con el 1 y 2-12. El coeficiente de la vista es -0,4 (error estándar 0,8), con el signo contrario al esperado y sin significancia; el del exceso de caución es -2,2 (1,9). El problema es de poder: con 3,5 p.p. de alícuota sobre una tasa de caución de unos 25%, el costo máximo es menos de 1 p.p., y además era integrable con títulos. Ese tamaño está dentro de un desvío del ruido diario. En cartera (figura `fig_ventana_dic25`) los fondos con más vista pasan de 45 a 33% en vista hacia enero, pero eso coincide con la RG 1096 (25-12), que amplió el cupo de plazo fijo a 50%, y con el tope de cauciones.

## 6. Dónde están las oportunidades

1. **El 15-4-2024 da un efecto medible, con traslado de alrededor de 60% del costo máximo, y la respuesta habitual a la TPM no lo explica.** Es el resultado central y conviene construir el paper alrededor de él. Lo próximo es robustez: excluir los fondos más chicos, ponderar por patrimonio, usar el rendimiento por clase (VCP neto) para el cliente, y probar la exposición medida antes del 12-3 para descartar la transición de los pases.
2. **La respuesta de cartera aparece en el segundo escalón.** La recomposición vista a plazo fijo de los fondos expuestos ocurre alrededor del 15-5, no del 15-4. Es un outcome de cantidad que vale un estudio de evento semanal propio, con la salvedad de que el 15-5 también gravó la caución tomadora.
3. **Grupo A, lado banco.** Sigue siendo la variación más limpia si se consigue la tasa de la vista remunerada por entidad (SISCEN-0002). Del lado fondo no es viable porque la CNV no abre la vista por banco y 49 de los 61 fondos solo la abren en balances al 31 de diciembre.
4. **Diciembre de 2025 se descarta como validación de signo contrario**, por poder y por contaminación con RG 1092 y RG 1096.
5. Las clases vinculadas con billeteras se pueden sumar sobre el resultado 1 (captación por canal), como proponía Martín.
