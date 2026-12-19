# Contexto de trabajo

Lo que una sesión nueva (de cualquiera del equipo o de un asistente) necesita saber para no volver a preguntar. Actualizado al 19-dic-2026.

## Encuadre

Propuesto por Martín Tobal. Cómo los encajes sobre los pasivos que crean las billeteras y los fondos money market afectan:

1. las tasas que pagan los bancos (a la vista y a plazo fijo de los fondos),
2. la cartera de los FCI MM (vista, plazo fijo tradicional, precancelable, caución, títulos),
3. el rendimiento neto que recibe el cliente.

Shocks: A 7429 (ene-2022, encaje del 100% sobre cuentas de PSP con fondos de clientes) y la escalera sobre la vista de los FCI MM: 0 a 10% (abr-2024), 10 a 15% (may-2024), 15 a 20% (nov-2024), extensión a precancelables (ene-2025), 20 a 30% y 30 a 40% (ago-2025, dos subas a dos semanas una de otra).

Primera entrega de Martín: cartera_detalle (inversión × fecha desde la cartera CNV), reconciliada con `panel_fondo_semana`, más la tabla de normas.

## Estado al 19-dic-2026

El paper se arma alrededor del 15-abr-2024 (A 7988, 0 a 10% sobre la vista, integrado en efectivo). Con la exposición a la vista fija antes del anuncio y la respuesta habitual a la TPM estimada en el mismo modelo, un fondo con toda la cartera en vista pierde 4,5 p.p. de TNA más que uno sin vista, un traslado de alrededor de 0,64 del costo máximo. La recomposición de cartera aparece recién el 15-may. Dic-2025 queda descartado como validación; el Grupo A espera la tasa de la vista por entidad (SISCEN-0002, pedido al BCRA). Detalle en `Methodological_Notes/fondos_encajes/resultados_episodios_2026-12-09.md`.

Próximo: robustez del 15-abr (sin los fondos más chicos, ponderado por patrimonio, rendimiento por clase, exposición medida antes del 12-mar) y estudio de evento semanal de cartera alrededor del 15-may.

## Qué tiene y qué no tiene la cartera CNV

Revisado sobre los html crudos, no sólo sobre lo procesado.

- Cada fila es una línea de la cartera tal como la carga la gerente: "Pzo Fi $ Bco Nacion", "Caucion Colocadora $ Merval", un título, etc. Trae el % del patrimonio. El monto sale de multiplicar por el patrimonio de la cartera.
- Hay una línea por banco que suma todos los plazos fijos del fondo en ese banco. El build no agrega nada: viene así.
- **No hay** tasa, plazo, vencimiento ni fecha de constitución. **No se distingue** precancelable de tradicional. Sí aparecen aparte el plazo fijo UVA y los pases.
- Disponibilidades (la vista) viene sin banco. La depositaria no es el banco de la vista.
- La cartera reportada tiene rezago respecto de la fecha pedida (el archivo del 25-sep-2026 trae cartera al 11-sep). Usar `cartera_al`, no `fecha_pedida`.
- "Pasivos" aparece con signo positivo y suma para llegar al 100. Falta ver si el signo se pierde en la CNV o en el parseo.
- La contraparte es texto libre (56 nombres de plazo fijo). Falta el crosswalk a código de entidad BCRA (`ent`), que es lo que une cartera con balances.

Consecuencia para el diseño: la comparación tradicional vs precancelable dentro del fondo no sale de la CNV. Caminos: lado banco con balances (partidas 311736 y 311744 separan precancelables) o estados contables trimestrales de cada fondo, que suelen listar cada plazo fijo con tasa y vencimiento (sin verificar cobertura).

## Pendientes de datos

- Tasas por banco: no hay ninguna en el repo salvo la implícita mensual de `caracteristicas_bancos`. Candidato: series de tasas por entidad del BCRA.
- Volver a correr `build_dta.do`: `balances_bancos.dta` no tiene `lefi`, `leliq`, `pases_bcra`, `liq_publica`.
- 24 carteras cortadas por tiempo y 185 con `cartera_valida = 0`.
- `tipo_clase_cuota` sólo en dos días; para el resto, reglamentos.
- Filtrar fondos que no eran MM al principio (Mercado Fondo antes del 19-feb-2020, Cohen antes de ago-2021, Adcap IX antes de dic-2023).

Lista completa en `Data/docs/notas_revision_datos.md`.

## Convenciones

- Escritura en español, con la cadencia de un paper de economía aplicada. Nada de formatos de asistente: sin guiones largos, sin listas de viñetas decorativas, frases de largo normal.
- Pensar siempre en supuestos de identificación y en la literatura en la que se inserta el paper. Ser crítico con las propuestas, incluidas las nuestras.
- Gráficos con estilo académico consistente entre sí, no los colores ni el diseño por defecto de las herramientas.
- Estilo de figuras: el de `Code/analysis/episodios/comun.py` (serif, 9 pt, sin marco superior ni derecho, fechas en español). Cada figura se guarda en pdf y png.
- Comentarios de código cortos y en el mismo registro.
- Los scripts leen siempre de `Data/` del repo y escriben en `Code/output/<carpeta de análisis>/`. Nada de rutas absolutas ni a otros repos.
- Cada cambio entra a `main` por pull request desde una rama.
- Ningún asistente aparece como coautor ni colaborador en git.
- La Central de Deudores es microdato identificado (Ley 25.326): no entra a este repo ni se sube a ningún servicio.

## Mapa de archivos para arrancar

1. `README.md`: pregunta, diseño, datos y cómo correr.
2. `Methodological_Notes/README.md`: índice de notas, con el orden de lectura.
3. `Methodological_Notes/comun/inventario_bases_2026-12-05.md`: qué base sirve para qué.
4. `Regulation/cronologia_2019_2026/cronologia_regulatoria_2019_2026.md`, `cronologia_normativa.csv` y `alicuotas_efectivo_minimo.csv`.
5. `Methodological_Notes/archivo/diseno_identificacion_2026-09-20.md` y `review_debate_paper.md`: discusión previa del diseño.
