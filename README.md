# mm-encajes

Encajes sobre los pasivos de billeteras y fondos money market en Argentina: efecto sobre las tasas que pagan los bancos, la cartera de los FCI MM y el rendimiento que recibe el cliente. Universidad de San Andrés, con Martín Tobal y Danilo.

Shocks: A 7429 (encaje sobre cuentas de PSP, ene-2022) y la escalera de encajes sobre la vista de los FCI MM (A 7988 abr-2024, A 8000 may-2024, A 8119 nov-2024, A 8189 precancelables ene-2025, A 8281 y A 8289 ago-2025). La tabla completa está en `Regulation/cronologia_normativa.csv`.

Este repo se separó el 5-dic-2026 de `Fintech-Dynamics` (commit `f800355`), que sigue con las líneas que usan la Central de Deudores. Acá no hay nada de CENDEU.

## Qué hay

| Carpeta | Contenido |
|---|---|
| `Code/build/FondosCNV/` | Descarga y construcción de las bases de fondos (planilla diaria CNV, cartera semanal) y de los vínculos billetera ↔ fondo (04 a 07). `08_excel_datos.py` arma el Excel para circular |
| `Code/build/` | Balances bancarios del BCRA (`build_dta.do`), descargas de IEF, CAFCI, balhist y registro de PSP |
| `Code/analysis/` | Primeras pruebas: A 7429 por clase, controles, flujos, ventanas, entradas de billeteras, exploración de outcomes |
| `Code/output/` | Figuras y tablas de esas pruebas |
| `Regulation/` | Cronología normativa, alícuotas de efectivo mínimo por categoría y mes, resumen de comunicaciones |
| `Data/crosswalks/` | Fondo (planilla) ↔ ficha CNV; billetera ↔ fondo y clase, semana a semana, con la evidencia |
| `Data/docs/` | Diccionarios y notas de revisión de datos |
| `auditoria/` | Insumos de la auditoría de vínculos PSP ↔ FCI (convenios, presentaciones, hechos relevantes, capturas de Wayback) |
| `Methodological_Notes/` | Notas de diseño de la línea de fondos, revisión integral, inventario de bases y notas archivadas del debate |
| `exportables/` | Lo que se manda afuera: el Excel enviado a Tobal y dos presentaciones |
| `CONTEXTO.md` | Estado del proyecto, decisiones y convenciones de trabajo |

## Datos

`Data/raw/` y `Data/processed/` no van a git (unos 2,5 GB de fondos más los balances). En la máquina de Ivo son enlaces a `../Fintech-Dynamics/Data/`. En otra máquina, apuntarlos a una copia de esas carpetas o reconstruirlas con los scripts de `Code/build/`. Los scripts resuelven la raíz del repo solos.

Bases que se usan: `Data/processed/FondosCNV/` (cartera, paneles fondo × semana, fondo × día y clase × día), `balances_bancos.dta`, `caracteristicas_bancos.dta` e `ipc.dta`. Detalle y limitaciones en `Methodological_Notes/comun/inventario_bases_2026-12-05.md`.

## Orden

```
python3 Code/build/descargar_ief_selectivo.py
stata -b do Code/build/build_dta.do
# Code/build/FondosCNV: 01, 02, revisión manual de fondos_cnv_lfc.csv, 03, y después 04 a 08
```
