# mm-encajes

Encajes sobre la vista remunerada de los fondos money market en Argentina y su traslado al rendimiento de los fondos, a la cartera y al fondeo de los bancos. Universidad de San Andrés. Iván Urquiza, Martín Tobal y Danilo.

## Pregunta

Cuando el BCRA sube el encaje sobre los depósitos a la vista que forman el haber de los FCI money market, cuánto de ese costo pasa a la tasa que los bancos pagan a los fondos y, por esa vía, al rendimiento del cuotapartista; y cómo recomponen los fondos su cartera entre vista, plazo fijo y caución. El encaje sobre ese pasivo nace en 0% (A 6992, abr-2020) y sube a 10% (A 7988, 15-abr-2024), 15% (A 8000, 15-may-2024), 20% (A 8119, 1-nov-2024) y 40% (A 8281 y A 8289, ago-2025). Entre septiembre y noviembre de 2025 rige además el adicional de 3,5 p.p. (A 8306), que la A 8355 deja sin efecto el 1-dic-2025. La cronología completa está en `Regulation/`.

El repo se separó el 5-dic-2026 de `Fintech-Dynamics` (commit `f800355`), que sigue con las líneas que usan la Central de Deudores. Acá no entra nada de CENDEU.

## Diseño de identificación

El episodio central es el 15-abr-2024. Es el único escalón integrado en efectivo en la cuenta corriente en el BCRA, aplicado a todos los bancos por igual y sin otra norma de encaje en la misma semana. La variación viene del corte transversal de fondos: la proporción de la cartera en vista antes del anuncio (11-abr) va de 38% (p25) a 64% (p75) en 57 fondos. La exposición se fija con el promedio de las últimas cuatro carteras CNV en los 45 días previos al anuncio, para que no responda al tratamiento.

La amenaza principal es la respuesta habitual: la vista reprecia más rápido que el plazo fijo, así que un fondo con más vista baja su rendimiento más que otro cada vez que baja la tasa de política, haya o no encaje. Y el 11-abr, día del anuncio, la TPM bajó de 80 a 70. Por eso el efecto del encaje y esa respuesta se estiman en el mismo modelo, en primeras diferencias diarias del rendimiento bruto fechado por día de devengamiento:

```
Δy_it = a_i + d_t + Σ_{k=0..3} b_k v_i ΔTPM_{t-k} + Σ_e g_e v_i 1[t ∈ e] + u_it
```

`v_i` es la vista previa, `d_t` absorbe todo lo común del día y los `b_k` se identifican en las bajas de TPM sin cambio de encaje (11-4, 25-4, 2-5, 14-5 y 6-12-2024). La inferencia usa errores agrupados por fondo y, además, aleatorización del día del evento sobre los días sin cambios de TPM ni de encaje.

Resultado actual (nota del 9-dic): un fondo con toda la cartera en vista pierde 4,5 p.p. de TNA más que uno sin vista (e.e. 1,6; p de aleatorización 0,007). Contra un costo máximo de 7 p.p. (10% de alícuota por una TPM de 70%), el traslado es de alrededor de 0,64. La recomposición de cartera aparece en el segundo escalón (15-may), no en el primero. Diciembre de 2025 no sirve como validación de signo contrario por falta de poder y contaminación con las RG CNV 1092 y 1096. El Grupo A solo es viable del lado banco con la tasa de la vista por entidad, que hay que pedir al BCRA.

Detalle y discusión en `Methodological_Notes/fondos_encajes/fichas_episodios_2026-12-08.md` y `resultados_episodios_2026-12-09.md`.

## Estructura

| Carpeta | Contenido |
|---|---|
| `Code/build/` | Construcción de bases. `FondosCNV/` arma los paneles de fondos (planilla diaria y cartera semanal CNV) y los vínculos billetera y fondo; el resto baja balances del BCRA, IEF, CAFCI y el registro de PSP |
| `Code/analysis/episodios/` | Núcleo actual: exposición fija, modelo y estudio de evento de abr-2024, ventanas, sensibilidad, dic-2025 |
| `Code/analysis/tasa_vista/` | Tasa de la vista remunerada revelada por fondo |
| `Code/analysis/fichas_episodios/` | Números de las fichas de los tres episodios |
| `Code/analysis/a7429/` | Pruebas anteriores sobre la A 7429 (encaje a cuentas de PSP, ene-2022) y entradas de billeteras |
| `Code/output/` | Una subcarpeta por carpeta de análisis (más `build/` para los chequeos de las bases), con tablas en csv y figuras en pdf y png |
| `Data/crosswalks/` | Fondo de la planilla y ficha CNV; billetera, fondo y clase, semana a semana |
| `Data/docs/` | Diccionarios de variables y notas de revisión de datos |
| `Data/auditoria_psp/` | Insumos de la auditoría de vínculos PSP y FCI (convenios, presentaciones, hechos relevantes, Wayback) |
| `Methodological_Notes/` | Notas de diseño y resultados. Índice en su `README.md` |
| `Regulation/` | Cronología normativa, alícuotas de efectivo mínimo y cronología regulatoria 2019-2026 |
| `exportables/` | Lo que se mandó afuera: el Excel de datos, la base de los eventos de encaje y dos presentaciones |
| `CONTEXTO.md` | Estado del proyecto, decisiones y convenciones de trabajo |

## Datos

En git van los crosswalks, los diccionarios, la normativa y las salidas del análisis (tablas y figuras chicas). No van `Data/raw/` ni `Data/processed/`: son unos 2,5 GB entre los crudos de la CNV y los balances.

En la máquina de Ivo, `Data/raw` y `Data/processed` son enlaces simbólicos a `../Fintech-Dynamics/Data/`. En otra máquina hay dos caminos.

1. Pedirle a Ivo una copia de esas dos carpetas y enlazarlas:

   ```bash
   ln -s /ruta/a/la/copia/processed Data/processed
   ln -s /ruta/a/la/copia/raw Data/raw
   ```

2. Reconstruirlas con `Code/build/`. Las descargas de la CNV no responden desde servidores en la nube; hay que correrlas desde una máquina local. El detalle está en `Code/build/FondosCNV/README.md`.

Lo que usa el análisis actual:

| Archivo | Qué es | Sale de |
|---|---|---|
| `Data/processed/FondosCNV/panel_fondo_dia.parquet` | Fondo × día: VCP, rendimiento bruto, honorarios, flujos | `FondosCNV/03` |
| `Data/processed/FondosCNV/panel_fondo_semana.parquet` | Fondo × semana con composición de cartera | `FondosCNV/03` |
| `Data/processed/FondosCNV/carteras_ancha.parquet` | Cartera semanal CNV en columnas por tipo de activo | `FondosCNV/03` |
| `Data/processed/FondosCNV/carteras_lineas.parquet` | Cartera línea por línea, con la contraparte | `FondosCNV/02` |
| `Data/raw/bcra_tasas/bcra_tasas_diarias.csv` | Series diarias del BCRA (TPM, pases, plazo fijo, vista remunerada) | `analysis/tasa_vista/01` |
| `Data/processed/balances_bancos.dta` | Balances por entidad y mes | `build/build_dta.do` |

Limitaciones conocidas de cada base en `Methodological_Notes/comun/inventario_bases_2026-12-05.md` y `Data/docs/notas_revision_datos.md`.

## Cómo correr

Python 3.12. Desde la raíz del repo:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Todos los scripts resuelven la raíz del repo solos y leen de `Data/`, así que se corren desde cualquier carpeta. Orden para reproducir los resultados de abr-2024:

```bash
python Code/analysis/tasa_vista/01_bcra_tasas.py          # baja las tasas del BCRA
python Code/analysis/episodios/01_exposicion.py           # exposición fija por episodio
python Code/analysis/episodios/02_modelo_abr24.py         # modelo conjunto TPM y encaje
python Code/analysis/episodios/03_estudio_evento_abr24.py
python Code/analysis/episodios/04_graficos_ventana.py
python Code/analysis/episodios/05_sensibilidad_tasa_vista.py
python Code/analysis/episodios/06_modelo_dic25.py
python Code/analysis/episodios/07_base_eventos_excel.py   # base en Excel de los eventos de encaje
```

`02_modelo_abr24.py` toma la cantidad de rezagos de la TPM de la variable de entorno `K` (3 por defecto). Las salidas van a `Code/output/episodios/`. La tasa revelada se reproduce con `tasa_vista/02` a `05`, y las fichas con `fichas_episodios/01` a `04`, en orden.

Para reconstruir las bases desde cero:

```bash
python Code/build/descargar_ief_selectivo.py
stata -b do Code/build/build_dta.do
# Code/build/FondosCNV: notebooks 01 y 02, revisión manual de Data/crosswalks/fondos_cnv_lfc.csv, 03, y después 04 a 08
```

## Cómo trabajamos

Cada cambio va en una rama y entra a `main` por pull request. Las notas nuevas van en `Methodological_Notes/fondos_encajes/` con la fecha en el nombre; cuando una queda superada se mueve a `archivo/`. Convenciones de redacción, gráficos y código en `CONTEXTO.md`.
