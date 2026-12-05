# Contexto de trabajo

Lo que una sesión nueva (de cualquiera del equipo o de un asistente) necesita saber para no volver a preguntar. Actualizado al 5-dic-2026.

## Encuadre

Propuesto por Martín Tobal. Cómo los encajes sobre los pasivos que crean las billeteras y los fondos money market afectan:

1. las tasas que pagan los bancos (a la vista y a plazo fijo de los fondos),
2. la cartera de los FCI MM (vista, plazo fijo tradicional, precancelable, caución, títulos),
3. el rendimiento neto que recibe el cliente.

Shocks: A 7429 (ene-2022, encaje del 100% sobre cuentas de PSP con fondos de clientes) y la escalera sobre la vista de los FCI MM: 0 a 10% (abr-2024), 10 a 15% (may-2024), 15 a 20% (nov-2024), extensión a precancelables (ene-2025), 20 a 30% y 30 a 40% (ago-2025, dos subas a dos semanas una de otra).

Primera entrega de Martín: cartera_detalle (inversión × fecha desde la cartera CNV), reconciliada con `panel_fondo_semana`, más la tabla de normas.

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
- Comentarios de código cortos y en el mismo registro.
- Ningún asistente aparece como coautor ni colaborador en git.
- La Central de Deudores es microdato identificado (Ley 25.326): no entra a este repo ni se sube a ningún servicio.

## Mapa de archivos para arrancar

1. `Methodological_Notes/comun/inventario_bases_2026-12-05.md`: qué base sirve para qué.
2. `Methodological_Notes/A_fondos_encajes/`: fuentes, integración PSP ↔ MM y vínculos billetera ↔ fondo.
3. `Methodological_Notes/archivo/diseno_identificacion_2026-09-20.md` y `review_debate_paper.md`: discusión previa del diseño.
4. `Regulation/cronologia_normativa.csv` y `alicuotas_efectivo_minimo.csv`.
