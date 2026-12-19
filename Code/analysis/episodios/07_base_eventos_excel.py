# Base en Excel alrededor de los cuatro escalones de encaje sobre la vista de los FCI MM,
# para comparar fondos según su exposición previa a la vista.
# Tres hojas: leeme (eventos, exposición, variables y por qué hay dos frecuencias),
# diaria (fondo x día, los cuatro eventos apilados) y semanal (fondo x semana, idem).
# Ventana: VENTANA_MESES meses antes y después de la vigencia (3 por defecto).
import os
import numpy as np
import pandas as pd
from comun import RAIZ, FD, CNV, OUT

VENT = int(os.environ.get("VENTANA_MESES", 3))
XLSX = RAIZ / "exportables/base_eventos_encaje_fci_mm.xlsx"

# Corte de la exposición: carteras con fecha estrictamente anterior al anuncio. En abr-2024
# solo las del 22-3 al 5-4, posteriores al fin de los pases del BCRA con FCI (18-3).
EVENTOS = {
    "abr24": dict(norma="A 7988", anuncio="2024-04-11", vigencia="2024-04-15",
                  antes="0%", despues="10%", exp_desde="2024-03-22", exp_hasta="2024-04-05",
                  alcance="Vista de FCI MM (1.3.13), todos los bancos. Integración solo en efectivo.",
                  cercanas="12-3: fin de la tasa mínima de PF (A 7978) y TPM de 100 a 80. "
                           "18-3: fin de los pases del BCRA con FCI (A 7977). 11-4: TPM de 80 a 70, "
                           "anunciada junto con la A 7988. 25-4: TPM de 70 a 60. 2-5: TPM de 60 a 50. "
                           "14-5: TPM de 50 a 40. 15-5: A 8000."),
    "may24": dict(norma="A 8000", anuncio="2024-05-02", vigencia="2024-05-15",
                  antes="10%", despues="15%", exp_desde=None, exp_hasta=None,
                  alcance="Vista de FCI MM, todos los bancos. Mismo día: cauciones tomadoras de "
                          "bancos pasan de 0 a 15% (hasta 29 días) y 10% (30 días o más). Solo efectivo.",
                  cercanas="15-4: A 7988 (0 a 10%). 2-5: TPM de 60 a 50. 14-5: TPM de 50 a 40. "
                           "16-5: marco de pases a Lecap, con cupo según el stock de pases de cada "
                           "banco al 15-5. La exposición previa se mide después del 15-4."),
    "nov24": dict(norma="A 8119", anuncio="2024-10-17", vigencia="2024-11-01",
                  antes="15%", despues="20%", exp_desde=None, exp_hasta=None,
                  alcance="Vista de FCI MM, todos los bancos. Cauciones tomadoras de 15/10 a 20/15.",
                  cercanas="18-10: los bancos pueden colocar en caución (A 8119). 1-11: TPM de 40 a 35. "
                           "2-11: renumeración del texto ordenado (A 8124). 6-12: TPM de 35 a 32. "
                           "31-1-2025: A 8189 (precancelables)."),
    "ago25": dict(norma="A 8281 y A 8289", anuncio="2025-07-17", vigencia="2025-08-01",
                  antes="20%", despues="40%", exp_desde=None, exp_hasta=None,
                  alcance="Vista de FCI MM, incluidos los precancelables desde la opción. A 8281 "
                          "(17-7) lleva de 20 a 30 y A 8289 (31-7) de 30 a 40; el 30% no rigió "
                          "ningún día. Cauciones y pases tomadores 40/35.",
                  cercanas="10-6: fin de los puts. 10-7: fin de las LEFI; desde ahí no hay TPM formal. "
                           "25-7: pases pasivos con el encaje de cauciones (A 8286). 18-8: integración "
                           "diaria y +5 p.p. al Grupo A desde el 19-8 (A 8302). 1-9: +3,5 p.p. a todas "
                           "las obligaciones (A 8306) y cómputo neto de pases y cauciones (A 8305). "
                           "La exposición se corta en el anuncio de la A 8281."),
}

# --- Limpieza de carteras_lineas -------------------------------------------------------
# Líneas con pct > 100,5 son montos en pesos cargados en la columna de % (127 a nivel
# detalle, 150 en total). Entre 100 y 100,5 es redondeo con pasivos chicos y se deja.
# La cartera fechada en 2005 (Lombard Ahorro, sin porcentajes) se descarta.
lin = pd.read_parquet(CNV / "carteras_lineas.parquet")
malas = lin[(lin.pct > 100.5) | (lin.cartera_al.dt.year < 2019)]
malas_k = malas[["lfc", "cartera_al"]].drop_duplicates()
malas.to_csv(OUT / "limpieza_carteras_lineas.csv", index=False)
print(f"carteras_lineas: {(lin.pct > 100.5).sum()} líneas con pct > 100,5 y "
      f"{(lin.cartera_al.dt.year < 2019).sum()} de la cartera de 2005; {len(malas_k)} carteras descartadas")
malas_k = set(zip(malas_k.lfc.astype(str), malas_k.cartera_al.astype("datetime64[ns]")))

def cartera_ok(df):
    k = list(zip(df.lfc.astype(str), df.cartera_al.astype("datetime64[ns]")))
    return (df.cartera_valida == 1) & ~pd.Series([x in malas_k for x in k], index=df.index) \
        & (df.cartera_al.dt.year >= 2019)

# --- Exposición fija por evento --------------------------------------------------------
a = pd.read_parquet(CNV / "carteras_ancha.parquet")
a = a[a.clasificacion_cnv == "Plazo Fijo"].drop_duplicates(["lfc", "cartera_al"])
a = a[cartera_ok(a)].copy()
cols = ["pct_disponibilidades", "pct_plazo_fijo", "pct_caucion", "pct_titulos"]
a[cols] = a[cols].fillna(0)
a["lfc"] = a.lfc.astype(str)

def exposicion(ev):
    c = pd.Timestamp(ev["anuncio"])
    if ev["exp_desde"]:
        x = a[(a.cartera_al >= ev["exp_desde"]) & (a.cartera_al <= ev["exp_hasta"])]
    else:
        x = a[(a.cartera_al < c) & (a.cartera_al >= c - pd.Timedelta(days=45))]
        x = x.sort_values("cartera_al").groupby("lfc").tail(4)
    g = x.groupby("lfc").agg(fondo_cnv=("fondo_cnv", "last"), exp_vista=("pct_disponibilidades", "mean"),
                             exp_pf=("pct_plazo_fijo", "mean"), exp_caucion=("pct_caucion", "mean"),
                             exp_titulos=("pct_titulos", "mean"), pn_pre=("pn_cartera", "mean"),
                             n_carteras=("cartera_al", "size"), primera=("cartera_al", "min"),
                             ultima=("cartera_al", "max"))
    g = g[g.n_carteras >= 2].copy()
    med = g.exp_vista.median()
    g["grupo"] = np.where(g.exp_vista > med, "alto", "bajo")
    g["pn_pre"] = g.pn_pre / 1e6
    return g.reset_index(), med

cw = pd.read_csv(RAIZ / "Data/crosswalks/fondos_cnv_lfc.csv")
cw = cw[cw.revisado == 1][["cod_cnv", "lfc"]].astype({"lfc": str})

# --- Insumos diarios y semanales -------------------------------------------------------
d = pd.read_parquet(CNV / "panel_fondo_dia.parquet").sort_values(["cod_cnv", "fecha"])
d["fecha_dev"] = d.groupby("cod_cnv").fecha.shift(1)
d["tna_neta"] = d.tna_bruta - d.fee_medio
d["flujo_pn"] = 100 * d.flujo / d.groupby("cod_cnv").pn.shift(1)
d["semana"] = d.fecha.dt.to_period("W-FRI").dt.end_time.dt.normalize()
# rendimiento efectivo de la semana, componiendo los días (en %)
d["r_dia"] = d.tna_neta / 100 * d.dias / 365
rs = (d.dropna(subset=["r_dia"]).groupby(["cod_cnv", "semana"])
        .agg(rend_semana_neto=("r_dia", lambda r: 100 * (np.prod(1 + r) - 1))).reset_index())

t = pd.read_csv(FD / "raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
t = t[["tpm", "pases_terceros_1d", "vista_rem_psf", "badlar_priv"]]
t = t.reindex(pd.date_range(t.index.min(), t.index.max())).ffill(limit=5)
t.loc[t.index > "2025-07-10", "tpm"] = np.nan   # fin de las LEFI: no hay TPM formal

s = pd.read_parquet(CNV / "panel_fondo_semana.parquet").sort_values(["cod_cnv", "semana"])
s["flujo_pn"] = 100 * s.flujo / s.groupby("cod_cnv").pn.shift(1)
s = s.merge(rs, on=["cod_cnv", "semana"], how="left")
s["tna_neta"] = s.tna_bruta - s.fee_medio
ok = s.cartera_al.notna()
s.loc[ok, "cartera_ok"] = cartera_ok(s[ok].assign(lfc=s.loc[ok, "lfc"].astype(str))).astype(int)
comp = ["pct_disponibilidades", "pct_plazo_fijo", "pct_caucion", "pct_titulos"]
s.loc[s.cartera_ok != 1, comp] = np.nan
s.loc[s.cartera_ok == 1, comp] = s.loc[s.cartera_ok == 1, comp].fillna(0)


# --- Armado por evento, apilado ------------------------------------------------------
COSTO = {"abr24": "10 x 70 = 7,0", "may24": "5 x 40 = 2,0", "nov24": "5 x 35 = 1,8",
         "ago25": "20 x 40 = 8,0 (pases)"}
fichas, dia_l, sem_l = [], [], []
for ev, f in EVENTOS.items():
    vig = pd.Timestamp(f["vigencia"])
    ini, fin = vig - pd.DateOffset(months=VENT), vig + pd.DateOffset(months=VENT)
    g, med = exposicion(f)
    g = g.merge(cw, on="lfc", how="left")
    k = g[["cod_cnv", "exp_vista", "grupo"]].dropna(subset=["cod_cnv"]).copy()
    k["exp_alta"] = (k.grupo == "alto").astype(int)

    x = d[(d.fecha >= ini) & (d.fecha <= fin)].merge(k, on="cod_cnv").join(t, on="fecha_dev")
    dias = np.sort(x.fecha_dev.dropna().unique())
    x["dia_rel"] = np.searchsorted(dias, x.fecha_dev.values) - np.searchsorted(dias, vig.to_datetime64())
    x.loc[x.fecha_dev.isna(), "dia_rel"] = np.nan
    dia_l.append(x.assign(evento=ev))

    w = s[(s.semana >= ini) & (s.semana <= fin + pd.Timedelta(days=6))].merge(k, on="cod_cnv")
    w["semana_rel"] = (w.semana - (vig + pd.Timedelta(days=(4 - vig.weekday()) % 7))).dt.days // 7
    sem_l.append(w.assign(evento=ev))

    q = g.exp_vista.quantile([.25, .5, .75]).round(0).astype(int).tolist()
    fichas.append([ev, f["norma"], f"{pd.Timestamp(f['anuncio']):%d-%m-%Y}", f"{vig:%d-%m-%Y}",
                   f"{f['antes']} a {f['despues']}", COSTO[ev], f["alcance"] + " " + f["cercanas"],
                   f"{len(k)} fondos; {q[0]} / {q[1]} / {q[2]}"])
    print(f"{ev}: {len(k)} fondos, vista p25/p50/p75 {q}; diaria {len(x)} filas, semanal {len(w)} filas")

D = pd.concat(dia_l)
D["pn"], D["flujo"] = D.pn / 1e6, D.flujo / 1e6
D = D.rename(columns={"tna_neta": "rend_neto", "tna_bruta": "rend_bruto", "fee_medio": "honorarios",
                      "pn": "patrimonio", "pases_terceros_1d": "tasa_pases", "vista_rem_psf": "tasa_vista_bcra"})
D = D[["evento", "fecha", "dia_rel", "cod_cnv", "fondo", "gerente", "exp_vista", "exp_alta", "rend_neto",
       "rend_bruto", "honorarios", "patrimonio", "flujo", "flujo_pn", "tpm", "tasa_pases",
       "tasa_vista_bcra"]].sort_values(["evento", "cod_cnv", "fecha"], key=lambda c: c.map(
           {e: i for i, e in enumerate(EVENTOS)}) if c.name == "evento" else c)
S = pd.concat(sem_l)
S["pn"], S["flujo"] = S.pn / 1e6, S.flujo / 1e6
S = S.rename(columns={"tna_neta": "rend_neto", "fee_medio": "honorarios", "pn": "patrimonio",
                      "rend_semana_neto": "rend_semana", "pct_disponibilidades": "vista",
                      "pct_plazo_fijo": "plazo_fijo", "pct_caucion": "caucion", "pct_titulos": "titulos"})
S = S[["evento", "semana", "semana_rel", "cod_cnv", "fondo", "gerente", "exp_vista", "exp_alta", "rend_neto",
       "rend_semana", "honorarios", "patrimonio", "flujo", "flujo_pn", "vista", "plazo_fijo", "caucion",
       "titulos", "cartera_al"]].sort_values(["evento", "cod_cnv", "semana"], key=lambda c: c.map(
           {e: i for i, e in enumerate(EVENTOS)}) if c.name == "evento" else c)
for df, cc in [(D, ["cod_cnv", "dia_rel"]), (S, ["cod_cnv", "semana_rel"])]:
    for c in cc:
        df[c] = df[c].round().astype("Int64")

# --- Texto de la hoja leeme ------------------------------------------------------------
INTRO = ("Esta base sigue a los fondos money market en pesos alrededor de los cuatro escalones del encaje "
         "sobre los depósitos a la vista que forman su cartera. La pregunta es si los fondos que tenían más "
         f"cartera en vista antes de cada suba cambiaron más que el resto su rendimiento, sus flujos o su "
         f"composición. Cada evento cubre {VENT} meses antes y {VENT} meses después de la vigencia. "
         "Hay dos hojas de datos con los cuatro eventos apilados; la columna evento los separa. Como las "
         "ventanas de abr24 y may24 se superponen, un mismo fondo y día puede aparecer en los dos.")
EXPO = ("exp_vista es la exposición de cada fondo al evento y no cambia dentro del evento. Es el promedio del % "
        "del patrimonio en cuentas a la vista en las carteras semanales de la CNV anteriores al anuncio. "
        "En abr24 se usan solo las carteras del 22-3 al 5-4-2024, porque hasta el 18-3 el BCRA barría la vista "
        "de los fondos con pases y la cartera de marzo no refleja la posición normal. En los otros tres eventos, "
        "las últimas cuatro carteras de los 45 días previos al anuncio. Ejemplo: un fondo con 70, 64 y 68% en "
        "vista el 22-3, el 28-3 y el 5-4 tiene exp_vista = 67 en abr24. exp_alta vale 1 si exp_vista supera la "
        "mediana de los fondos del evento (46% en abr24) y sirve para graficar dos grupos; para estimar conviene "
        "la exposición continua. El costo aproximado del encaje es la suba de la alícuota por la tasa de política: "
        "lo que deja de ganar el banco por cada peso de vista, en puntos de tasa.")
FREC = ("Hay una base diaria y otra semanal porque los datos nacen así. El rendimiento sale del valor de la "
        "cuotaparte, que la CNV publica todos los días; el efecto del encaje sobre el rendimiento se ve en uno o "
        "dos días y se mezcla en pocas semanas con las bajas de la tasa de política, así que hay que mirarlo en "
        "diario. La composición de la cartera (vista, plazo fijo, caución) solo existe una vez por semana, en la "
        "cartera que informa cada fondo; los flujos y los honorarios están en las dos. Pasar la cartera a diario "
        "repetiría el mismo dato siete días, y llevar el rendimiento a semanal promedia justo el salto que interesa.")
NOTAS = ("Fuentes: planilla diaria y cartera semanal de la CNV, tasas diarias del BCRA (API de estadísticas) y "
         "las comunicaciones A citadas. Muestra: fondos money market en pesos con al menos dos carteras válidas "
         "antes del anuncio. Limpieza: se descartaron 24 carteras con montos en pesos cargados como porcentaje y "
         "una cartera fechada en 2005. El rendimiento diario tiene días atípicos de algunos fondos (fin de mes, "
         "errores de carga) y no se recortó: conviene usar medianas o recortar antes de promediar. En may24 la "
         "exposición se mide después del primer escalón. Desde el 11-7-2025 no hay tasa de política; para ago25 "
         "usar tasa_pases. Código: Code/analysis/episodios/07_base_eventos_excel.py del repo mm-encajes.")
VARS = [
    ("Ambas", "evento", "abr24, may24, nov24 o ago25 (ver la tabla de eventos)."),
    ("Ambas", "cod_cnv", "Código del fondo en la CNV."),
    ("Ambas", "fondo, gerente", "Nombre del fondo y sociedad gerente."),
    ("Ambas", "exp_vista", "Exposición del fondo al evento: % del patrimonio en vista antes del anuncio (fija)."),
    ("Ambas", "exp_alta", "1 si exp_vista está por encima de la mediana del evento; 0 si no."),
    ("Ambas", "rend_neto", "Rendimiento neto de la cuotaparte, TNA en %. Es lo que cobra el cuotapartista (semanal: promedio de la semana)."),
    ("Ambas", "honorarios", "Honorarios de gerente y depositaria más gastos, % anual."),
    ("Ambas", "patrimonio", "Patrimonio neto del fondo, millones de pesos (semanal: último día)."),
    ("Ambas", "flujo", "Suscripciones menos rescates, millones de pesos (semanal: suma de la semana). No incluye rendimiento."),
    ("Ambas", "flujo_pn", "flujo como % del patrimonio del día o la semana anterior."),
    ("Diaria", "fecha", "Día de la cotización."),
    ("Diaria", "dia_rel", "Días hábiles respecto de la vigencia: 0 es el primer rendimiento que se devenga con el encaje nuevo."),
    ("Diaria", "rend_bruto", "rend_neto + honorarios: lo que rinde la cartera antes de honorarios."),
    ("Diaria", "tpm", "Tasa de política monetaria, TNA %, del día en que se devenga el rendimiento (hábil anterior). Vacía desde el 11-7-2025."),
    ("Diaria", "tasa_pases", "Tasa de pases entre terceros a 1 día, TNA %, mismo día que tpm."),
    ("Diaria", "tasa_vista_bcra", "Tasa promedio del sistema por la vista remunerada de prestadores de servicios financieros, TNA %, mismo día que tpm."),
    ("Semanal", "semana", "Viernes en que cierra la semana."),
    ("Semanal", "semana_rel", "Semanas respecto de la semana que contiene la vigencia (0 = esa semana)."),
    ("Semanal", "rend_semana", "Rendimiento neto efectivo de la semana, en %, sin anualizar."),
    ("Semanal", "vista, plazo_fijo, caucion, titulos", "Composición de la cartera, % del patrimonio. Vacía si esa semana no hay cartera válida."),
    ("Semanal", "cartera_al", "Fecha de la cartera usada en la semana (la CNV informa con algunos días de rezago)."),
]

# --- Escritura -------------------------------------------------------------------------
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ANCHOS = [2, 9, 15, 11, 11, 12, 18, 72, 20]      # columnas A a I de la hoja leeme
CHARS = 150                                       # caracteres por línea en un bloque de B a I
fino = Side(style="thin")
wb = Workbook()
ws = wb.active
ws.title = "leeme"
ws.sheet_view.showGridLines = False
for j, a_ in enumerate(ANCHOS, 1):
    ws.column_dimensions[get_column_letter(j)].width = a_
fila = [1]

def titulo(txt, size=11):
    ws.cell(fila[0], 2, txt).font = Font(bold=True, size=size)
    fila[0] += 1

def parrafo(txt):
    r = fila[0]
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=9)
    c = ws.cell(r, 2, txt)
    c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[r].height = 15 * (len(txt) // CHARS + 1)
    fila[0] += 2

def tabla(enc, filas, span=None):
    # span: columna inicial de cada campo (la última se extiende hasta la I)
    cols = span or list(range(2, 2 + len(enc)))
    def poner(r, vals, negrita=False):
        for i, v in enumerate(vals):
            c0 = cols[i]; c1 = (cols[i + 1] - 1) if i + 1 < len(cols) else 9
            if c1 > c0:
                ws.merge_cells(start_row=r, start_column=c0, end_row=r, end_column=c1)
            c = ws.cell(r, c0, v)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if negrita:
                c.font = Font(bold=True)
            for cc in range(c0, c1 + 1):
                ws.cell(r, cc).border = Border(bottom=fino) if negrita else Border()
        ancho = [sum(ANCHOS[cols[i] - 1:((cols[i + 1] - 1) if i + 1 < len(cols) else 9)]) for i in range(len(vals))]
        lin = max(len(str(v)) // max(a_ - 1, 1) + 1 for v, a_ in zip(vals, ancho))
        ws.row_dimensions[r].height = 15 * lin
    poner(fila[0], enc, True)
    fila[0] += 1
    for v in filas:
        poner(fila[0], v)
        fila[0] += 1
    for cc in range(2, 10):
        ws.cell(fila[0] - 1, cc).border = Border(bottom=fino)
    fila[0] += 1

titulo("Encaje sobre la vista de los FCI money market: base alrededor de cuatro escalones", 13)
fila[0] += 1
parrafo(INTRO)
titulo("1. Qué pasa en cada evento")
tabla(["Evento", "Norma", "Anuncio", "Vigencia", "Alícuota", "Costo aprox. (p.p.)",
       "Qué cubre y qué más cambió cerca", "Fondos; exp_vista p25 / p50 / p75"], fichas)
titulo("2. La exposición")
parrafo(EXPO)
titulo("3. Por qué hay una hoja diaria y otra semanal")
parrafo(FREC)
titulo("4. Variables")
tabla(["Hoja", "Variable", "Definición"], VARS, span=[2, 3, 5])
titulo("5. Fuentes, muestra y advertencias")
parrafo(NOTAS)

FMT = {"fecha": "dd-mm-yyyy", "semana": "dd-mm-yyyy", "cartera_al": "dd-mm-yyyy",
       "patrimonio": "#,##0.0", "flujo": "#,##0.0", "rend_semana": "0.000"}
ANCHO = {"fondo": 30, "gerente": 32, "fecha": 11, "semana": 11, "cartera_al": 11, "evento": 8, "cod_cnv": 8}
for nom, df in [("diaria", D), ("semanal", S)]:
    h = wb.create_sheet(nom)
    h.append(list(df.columns))
    for r in df.itertuples(index=False):
        h.append([None if (v is pd.NA or (isinstance(v, float) and np.isnan(v))) else
                  (v.to_pydatetime() if isinstance(v, pd.Timestamp) else v) for v in r])
    for c in h[1]:
        c.font = Font(bold=True)
        c.border = Border(bottom=fino)
        c.alignment = Alignment(horizontal="center", wrap_text=True)
    h.freeze_panes = "A2"
    h.auto_filter.ref = f"A1:{get_column_letter(df.shape[1])}{len(df) + 1}"
    for j, col in enumerate(df.columns, 1):
        L = get_column_letter(j)
        h.column_dimensions[L].width = ANCHO.get(col, 11)
        fmt = FMT.get(col) or ("0.00" if pd.api.types.is_float_dtype(df[col]) else None)
        if fmt:
            for c in h[L][1:]:
                c.number_format = fmt
wb.save(XLSX)
print("guardado:", XLSX, "| diaria", D.shape, "| semanal", S.shape)
