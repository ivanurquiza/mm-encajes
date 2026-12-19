# Escalera de especificaciones para el 15-4-2024 y si hay paper

Nota del 19-dic-2026. Código en `Code/analysis/episodios/08_escalera_abr24.py`; tablas en `Code/output/episodios/escalera_abr24.csv` (completa, con N y fondos) y `escalera_abr24_compacta.csv`; figuras `fig_escalera_es_abr24`, `fig_escalera_es_exposiciones` y `fig_escalera_diaria_abr24`.

## Diseño

Panel fondo × semana, 57 fondos MM en pesos. La exposición `v` es la proporción del patrimonio en vista en las carteras del 22-3 al 5-4-2024 (p25, p50 y p75 de 0,38, 0,46 y 0,62). La alternativa es la exposición previa al 12-3, que tiene una correlación de 0,64 con la principal. La ventana corta toma como pre las semanas al 22-3, 29-3 y 5-4, posteriores al fin de los pases del 18-3. Se saca la semana del anuncio (12-4, con la baja de TPM del 11-4). El post va del 19-4 al 10-5, antes de la A 8000. `v` va de 0 a 1, así que cada coeficiente es la diferencia entre un fondo con toda la cartera en vista y otro sin vista. Los errores están agrupados por fondo y el flujo/PN está winsorizado al 1 y 99%.

## Resultados

Coeficiente (error estándar). Un asterisco indica p < 0,05. En el paso 3 se informa el promedio de los coeficientes semanales del post. En la fila de placebo de fecha van la media y el desvío de 33 placebos.

| Paso | Rend. neto | Honorarios | Flujo/PN | Vista | PF | Caución |
|---|---|---|---|---|---|---|
| 0. DiD 2×2 (alto × post) | 0,52 (0,73) | -0,01 (0,01) | -0,57 (4,60) | -2,27 (3,31) | -1,30 (1,87) | 1,63 (3,00) |
| 1. EF fondo y semana | 0,32 (0,81) | -0,01 (0,01) | -1,02 (5,05) | -2,29 (3,59) | -1,33 (2,03) | 1,58 (3,28) |
| 2. Exposición continua | 1,03 (3,05) | -0,02 (0,02) | 12,0 (15,8) | -9,80 (10,0) | -1,11 (3,70) | 8,94 (7,14) |
| 3. Estudio de evento, post | 2,85 | 0,00 | -0,94 | -15,6 | 3,75 | 10,0 |
| 4. + v × ΔTPM, semanal | -1,12 (2,95) | 0,00 (0,04) | 5,04 (14,2) | -0,15 (7,53) | 0,77 (4,16) | 0,42 (6,63) |
| 4. + v × ΔTPM, diario (modelo 02) | -4,52 (1,6) | | | | | |
| 5. Placebo de fecha (media, desvío) | 0,62 (1,67) | 0,09 (0,24) | -2,20 (6,44) | -11,3 (8,40) | 7,63 (7,99) | 1,09 (2,09) |
| 5. Exposición a caución en lugar de vista | -5,07 (3,55) | 0,05 (0,04) | -3,87 (14,5) | 28,3 (12,3)* | 14,0 (7,89) | -43,3 (9,16)* |
| 6. Ponderado por patrimonio | 1,51 (3,93) | -0,02 (0,04) | -2,09 (6,39) | -40,9 (26,3) | 10,5 (7,87) | 32,9 (30,9) |
| 6. Sin fondos con títulos | 1,07 (3,14) | -0,02 (0,02) | 12,8 (16,2) | -6,34 (9,25) | -0,82 (3,81) | 7,37 (7,07) |
| 6. Sin el cuartil más chico | -1,14 (2,06) | -0,02 (0,05) | -1,41 (10,4) | -24,0 (10,1)* | 3,34 (5,57) | 23,0 (9,55)* |
| 6. Exposición antes del 12-3 | 0,93 (4,00) | -0,01 (0,02) | 16,1 (15,2) | 0,26 (11,4) | -4,55 (4,58) | 6,17 (10,6) |
| 6. Ventana larga ene-jul | 0,35 (4,43) | -0,07 (0,11) | 4,52 (10,2) | 8,40 (18,3) | -15,2 (8,19) | -1,45 (9,33) |
| 7. may-24 (5 p.p., costo 2,0) | -0,38 (5,25) | -0,03 (0,04) | 0,90 (23,2) | -26,0 (17,1) | 5,60 (8,73) | 7,05 (9,68) |
| 7. nov-24 (5 p.p., costo 1,8) | -5,36 (3,83) | -0,08 (0,10) | 20,7 (29,4) | -9,54 (8,98) | -2,32 (3,72) | 6,67 (3,58) |
| 7. ago-25 (20 p.p., costo 7,9) | 6,30 (2,66)* | -0,26 (0,54) | -16,0 (11,8) | -17,4 (8,12)* | 6,23 (5,02) | -0,88 (10,8) |

El costo es la alícuota adicional por la tasa de política vigente. En ago-25, como no hay TPM, se usa la tasa de pases entre terceros.

## Lectura paso por paso

**Pasos 0 a 2.** En la ventana corta no hay diferencia de rendimiento semanal entre fondos con mucha y poca vista: el coeficiente es chico, positivo y con un error de 3 p.p. Para comparar, el costo máximo es 7 p.p. Honorarios y flujos tampoco se mueven. En cartera, los fondos con más vista bajan la vista y suben la caución, pero ninguna de las dos diferencias es significativa.

**Paso 3.** El estudio de evento muestra lo que ya veíamos en el gráfico de ventana. Entre enero y la primera semana de marzo los coeficientes de cartera son enormes (-50 a -75 en vista) y las pretendencias se rechazan (p = 0,002 en vista y 0,001 en rendimiento). Eso es la salida de los pases. Medida después del 18-3, la exposición clasifica a los fondos según cómo resolvieron esa salida, así que no se puede leer nada que cruce el 18-3. Con la exposición previa al 12-3 el patrón de marzo se invierte, lo que confirma que es mecánico. Desde el 22-3 las dos semanas previas pasan el test en todos los outcomes, pero son dos semanas y el test tiene poco poder.

**Paso 4.** Acá está la diferencia entre la versión semanal y la diaria. En niveles semanales, controlar por la respuesta a la TPM lleva el coeficiente a -1,1 (2,95), sin poder para distinguirlo de cero ni de -4,5. El modelo diario en primeras diferencias, que es el que identifica la respuesta a la TPM en las bajas sin encaje, da -4,5 en los dos días del 15-4, con error de 1,6 y p de aleatorización de 0,007. La versión diaria en niveles (figura `fig_escalera_diaria_abr24`) reconcilia las dos. Con regresión de mediana, la brecha entre fondos se abre el 16-4 en unos -3,5 p.p. respecto del 8 al 11-4. Se profundiza a -6,4 con las bajas de TPM del 25-4 y el 2-5, y se cierra hacia el 20-5, cuando los plazos fijos de los fondos con poca vista se renuevan a tasas más bajas. Con MCO la serie es la misma pero corrida hacia arriba, porque unos pocos fondos con días atípicos de VCP arrastran la media. Esa es la razón por la que el promedio semanal no muestra nada.

**Paso 5.** El placebo de fecha es el resultado más importante de la nota para la parte de cartera. En 33 fechas sin encaje ni cambio de TPM, el mismo modelo da en promedio -11,3 en vista y +7,6 en plazo fijo. Es reversión a la media, porque la exposición se mide con las mismas carteras que forman el pre. El -9,8 observado en vista es igual a lo que da cualquier semana sin tratamiento. La única diferencia que sobrevive a los placebos es la caución: +8,9 observado contra 1,1 ± 2,1 en los placebos, y +23 (9,6) sin los fondos más chicos. Tiene una lectura económica clara. Entre el 15-4 y el 15-5 la vista pagaba encaje y la caución no, y la A 8000 extendió el encaje a la caución con el argumento de eliminar "distorsiones entre instrumentos de naturaleza similar". El placebo con exposición a caución confirma, otra vez, que los outcomes de cartera están dominados por reversión a la media.

**Paso 6.** El rendimiento semanal no cambia con ninguna variante. La caución es sensible a qué fondos entran: crece al sacar los chicos y al ponderar por patrimonio, pero el error ponderado es de 31.

**Paso 7.** No hay dosis-respuesta. Mayo da cero en rendimiento semanal. En el modelo diario da -4,2 contra un costo de 2, más de uno a uno, y coincide con la baja de TPM del 14-5. Noviembre da -5,4 (3,8) contra un costo de 1,8. Agosto de 2025 da +6,3 con el signo equivocado, en semanas con el fin de las LEFI y la suba de tasas de agosto. Ninguno de los tres sirve como réplica.

## Veredicto

Hay un resultado creíble y es angosto. El 15-4-2024, un encaje no remunerado del 10% sobre la vista bajó el rendimiento de los fondos en proporción a su vista previa. El traslado es de alrededor de 0,6 del costo máximo, identificado neto de la respuesta habitual a la TPM y con inferencia por aleatorización. La versión diaria en niveles lo muestra sin modelo: la brecha se abre el día exacto y dura hasta que la cartera de plazo fijo se renueva.

Lo que no es creíble hoy:
1. **Recomposición de cartera en abril.** Es reversión a la media y lo dicen los placebos. La caución es la excepción, y es sugestiva pero no robusta.
2. **Flujos y honorarios.** Dan cero. Los cuotapartistas no reaccionaron y las gerentes no absorbieron el costo con honorarios. Este es un resultado en sí mismo, aunque nulo.
3. **Persistencia en niveles.** No se puede separar del rezago de los plazos fijos.
4. **Dosis-respuesta con los otros escalones.** No aparece.

¿Alcanza para un paper? Para un artículo corto, sí. El hecho es nuevo: un impuesto implícito sobre un pasivo bancario específico, medido en el rendimiento del inversor no bancario. Tiene un diseño limpio y está bien ubicado entre la literatura de encajes como impuesto (Reinhart y Reinhart, 1999; Glocker y Towbin, 2012; Cordella et al., 2014) y la del canal de depósitos y los money market (Drechsler, Savov y Schnabl, 2017; Xiao, 2020). El formato natural es una revista de letters o un working paper de banco central. Para un paper de primera línea falta la otra mitad de la incidencia, qué parte del costo se queda el banco, y eso solo sale con la tasa de la vista por entidad (SISCEN-0002). Con ese dato el diseño pasa a ser dentro del banco, con el instrumento tratado contra el no tratado, y la recomposición hacia la caución entre el 15-4 y el 15-5 se vuelve un segundo resultado: arbitraje regulatorio que la propia autoridad cierra un mes después.

Próximos pasos en orden: (i) estimar el modelo diario con regresión de mediana o winsorizando el rendimiento, para que el resultado no dependa de días atípicos; (ii) caución diaria por fondo, si la planilla o los estados contables la permiten, para ver la sustitución entre el 15-4 y el 15-5 con más frecuencia que la cartera semanal; (iii) insistir con el pedido al BCRA.
