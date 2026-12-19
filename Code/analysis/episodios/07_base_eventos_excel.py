# Base en Excel alrededor de los cuatro escalones de encaje sobre la vista de los FCI MM,
# para comparar fondos según su exposición previa a la vista.
# Por evento: una hoja diaria (fondo x día, rendimiento y tasas) y una semanal
# (fondo x semana, cartera, flujos y rendimiento de la semana). Más una hoja con la
# ficha de cada evento, una con la exposición por fondo y un diccionario.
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

# --- Armado por evento -----------------------------------------------------------------
fichas, expos, hojas = [], [], {}
for ev, f in EVENTOS.items():
    vig = pd.Timestamp(f["vigencia"])
    ini, fin = vig - pd.DateOffset(months=VENT), vig + pd.DateOffset(months=VENT)
    g, med = exposicion(f)
    g = g.merge(cw, on="lfc", how="left")
    ex = g.assign(evento=ev)
    expos.append(ex)
    k = g[["cod_cnv", "lfc", "exp_vista", "grupo"]].dropna(subset=["cod_cnv"])

    x = d[(d.fecha >= ini) & (d.fecha <= fin)].merge(k, on="cod_cnv")
    x = x.join(t, on="fecha_dev")
    dias = np.sort(x.fecha_dev.dropna().unique())
    x["dia_evento"] = np.searchsorted(dias, x.fecha_dev.values) - np.searchsorted(dias, vig.to_datetime64())
    x.loc[x.fecha_dev.isna(), "dia_evento"] = np.nan
    x["pn"], x["flujo"] = x.pn / 1e6, x.flujo / 1e6
    hojas[f"{ev}_diaria"] = x[["fecha", "fecha_dev", "dia_evento", "cod_cnv", "lfc", "fondo", "gerente",
                              "exp_vista", "grupo", "tna_neta", "tna_bruta", "fee_medio", "dias",
                              "pn", "flujo", "flujo_pn", "tpm", "pases_terceros_1d",
                              "vista_rem_psf", "badlar_priv"]].sort_values(["cod_cnv", "fecha"])

    w = s[(s.semana >= ini) & (s.semana <= fin + pd.Timedelta(days=6))].merge(
        k.drop(columns="lfc"), on="cod_cnv")
    w["semana_evento"] = (w.semana - (vig + pd.Timedelta(days=(4 - vig.weekday()) % 7))).dt.days // 7
    w["pn"], w["flujo"] = w.pn / 1e6, w.flujo / 1e6
    hojas[f"{ev}_semanal"] = w[["semana", "semana_evento", "cod_cnv", "lfc", "fondo", "gerente",
                               "exp_vista", "grupo", "pn", "flujo", "flujo_pn", "fee_medio",
                               "tna_neta", "tna_bruta", "rend_semana_neto", "cartera_al",
                               "pct_disponibilidades", "pct_plazo_fijo", "pct_caucion",
                               "pct_titulos"]].sort_values(["cod_cnv", "semana"])

    q = g.exp_vista.quantile([.25, .5, .75]).round(1).tolist()
    corte = (f"Carteras del {pd.Timestamp(f['exp_desde']):%d-%m-%Y} al {pd.Timestamp(f['exp_hasta']):%d-%m-%Y}"
             if f["exp_desde"] else "Últimas cuatro carteras en los 45 días previos al anuncio")
    fichas.append({"evento": ev, "norma": f["norma"],
                   "anuncio": f"{pd.Timestamp(f['anuncio']):%d-%m-%Y}", "vigencia": f"{vig:%d-%m-%Y}",
                   "alicuota_antes": f["antes"], "alicuota_despues": f["despues"],
                   "alcance": f["alcance"], "medidas_cercanas": f["cercanas"],
                   "corte_exposicion": corte, "ventana": f"{ini:%d-%m-%Y} a {fin:%d-%m-%Y}",
                   "fondos": len(k), "exp_vista_p25": q[0], "exp_vista_mediana": q[1],
                   "exp_vista_p75": q[2],
                   "fondos_alto": int((k.grupo == "alto").sum()), "fondos_bajo": int((k.grupo == "bajo").sum())})
    print(f"{ev}: {len(k)} fondos, vista p25/p50/p75 {q}; diaria {len(x)} filas, semanal {len(w)} filas")

expo = pd.concat(expos)[["evento", "lfc", "cod_cnv", "fondo_cnv", "exp_vista", "grupo", "exp_pf",
                         "exp_caucion", "exp_titulos", "pn_pre", "n_carteras", "primera", "ultima"]]

DICC = [
    ("Todas", "evento", "Escalón de encaje: abr24 (A 7988), may24 (A 8000), nov24 (A 8119), ago25 (A 8281 y A 8289)."),
    ("Todas", "cod_cnv", "Código del fondo en la planilla diaria de la CNV."),
    ("Todas", "lfc", "Id del fondo en la ficha CNV (cartera semanal). Une con cod_cnv por Data/crosswalks/fondos_cnv_lfc.csv."),
    ("Todas", "exp_vista", "Exposición fija: % del patrimonio en disponibilidades (vista), promedio de las carteras CNV previas al anuncio. El corte de cada evento está en la hoja eventos. Para abr24, solo carteras del 22-3 al 5-4-2024, posteriores al fin de los pases del BCRA con FCI."),
    ("Todas", "grupo", "alto si exp_vista supera la mediana de los fondos del evento; bajo en otro caso."),
    ("exposicion", "exp_pf, exp_caucion, exp_titulos", "Igual que exp_vista para plazo fijo tradicional, caución y títulos (% del PN)."),
    ("exposicion", "pn_pre", "Patrimonio medio de las carteras usadas, millones de pesos."),
    ("exposicion", "n_carteras, primera, ultima", "Cantidad de carteras promediadas y fechas de la primera y la última. Se exigen al menos dos."),
    ("diaria", "fecha", "Día de la planilla diaria."),
    ("diaria", "fecha_dev", "Día hábil anterior con planilla del fondo. El rendimiento de fecha se devenga entre fecha_dev y fecha, así que las tasas del BCRA se pegan por fecha_dev."),
    ("diaria", "dia_evento", "Días hábiles entre fecha_dev y la vigencia (0 = el rendimiento que se devenga desde el día de vigencia)."),
    ("diaria", "tna_neta", "Rendimiento neto de la cuotaparte, anualizado: (VCP / VCP anterior - 1) / días x 365, en %. Promedio entre clases ponderado por patrimonio."),
    ("diaria", "tna_bruta", "tna_neta + fee_medio. Lo que rinde la cartera antes de honorarios; es igual entre clases del mismo fondo."),
    ("Diaria y semanal", "fee_medio", "Honorarios de sociedad gerente y depositaria más gastos, % anual, promedio entre clases ponderado por patrimonio."),
    ("diaria", "dias", "Días corridos entre fecha_dev y fecha (3 los lunes)."),
    ("Diaria y semanal", "pn", "Patrimonio neto del fondo, millones de pesos nominales (semanal: último día de la semana)."),
    ("Diaria y semanal", "flujo", "Suscripciones netas, millones de pesos: variación de cuotapartes x VCP, sumada entre clases (semanal: suma de la semana). No incluye rendimiento."),
    ("Diaria y semanal", "flujo_pn", "flujo / pn del período anterior, en %."),
    ("diaria", "tpm", "Tasa de política monetaria, TNA %, BCRA serie 160. Vacía desde el 11-7-2025 (fin de las LEFI, sin TPM formal)."),
    ("diaria", "pases_terceros_1d", "Tasa de pases entre terceros a 1 día, TNA %, BCRA serie 150."),
    ("diaria", "vista_rem_psf", "Tasa de la vista remunerada de prestadores de servicios financieros, TNA %, BCRA serie 1196. Es la referencia sistémica más cercana a la tasa que cobran los FCI por la vista."),
    ("diaria", "badlar_priv", "BADLAR de bancos privados, TNA %, BCRA serie 7."),
    ("semanal", "semana", "Viernes de cierre de la semana."),
    ("semanal", "semana_evento", "Semanas entre semana y la semana que contiene la vigencia (0 = esa semana)."),
    ("semanal", "tna_neta, tna_bruta", "Promedio de la semana ponderado por días."),
    ("semanal", "rend_semana_neto", "Rendimiento efectivo neto de la semana, en %: producto de (1 + tna_neta x días / 365) de los días de la semana, menos 1. No anualizado."),
    ("semanal", "cartera_al", "Fecha efectiva de la cartera CNV que se asigna a la semana (la CNV informa con rezago)."),
    ("semanal", "pct_disponibilidades, pct_plazo_fijo, pct_caucion, pct_titulos", "Composición de la cartera CNV, % del PN: vista, plazo fijo tradicional (no distingue precancelable), caución colocadora y títulos. Vacía cuando la semana no tiene cartera o la cartera no pasa los controles."),
    ("Fuentes", "", "Planilla diaria y cartera semanal de la CNV (Data/processed/FondosCNV), tasas diarias del BCRA (API de estadísticas v4) y normativa en Regulation/."),
    ("Muestra", "", "Fondos money market en pesos (clasificación CNV Plazo Fijo) con al menos dos carteras válidas en el corte de exposición y crosswalk revisado entre planilla y ficha. No se filtran fondos con títulos: exp_titulos está en la hoja exposicion para hacerlo."),
    ("Limpieza", "", "Se descartan las carteras con alguna línea por encima de 100,5% del PN (montos en pesos cargados como porcentaje) y la cartera fechada en 2005 de Lombard Ahorro. Las líneas entre 100 y 100,5 se dejan. Detalle en Code/output/episodios/limpieza_carteras_lineas.csv."),
    ("Cuidado", "", "El rendimiento diario tiene días atípicos (fines de mes y de trimestre, errores de carga de VCP); no se recortan. Las ventanas de abr24 y may24 se superponen. En may24 la exposición se mide después del primer escalón."),
    ("Código", "", "Code/analysis/episodios/07_base_eventos_excel.py. La ventana se cambia con la variable de entorno VENTANA_MESES."),
]
dicc = pd.DataFrame(DICC, columns=["hoja", "variable", "definicion"])

# --- Escritura -------------------------------------------------------------------------
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

for df in list(hojas.values()) + [expo]:
    for c in ("cod_cnv", "dia_evento", "semana_evento", "dias", "n_carteras"):
        if c in df:
            df[c] = df[c].round().astype("Int64")

# ficha de eventos en vertical: un evento por columna
fic = pd.DataFrame(fichas).set_index("evento").T.reset_index().rename(columns={"index": "campo"})
leeme = pd.DataFrame({"hoja": ["eventos", "exposicion", "diccionario"]
                      + [f"{e}_{t}" for e in EVENTOS for t in ("diaria", "semanal")],
                      "contenido": ["Ficha de cada escalón: norma, fechas, alícuotas, medidas cercanas y corte de la exposición.",
                                    "Exposición previa a la vista por fondo y evento, con el grupo alto o bajo.",
                                    "Definición y fuente de cada variable; limpieza y advertencias."]
                      + [f"{t.capitalize()} {EVENTOS[e]['norma']} (vigencia {pd.Timestamp(EVENTOS[e]['vigencia']):%d-%m-%Y}), "
                         + ("fondo x día: rendimiento, honorarios, flujos y tasas del BCRA."
                            if t == "diaria" else "fondo x semana: cartera, flujos y rendimiento de la semana.")
                         for e in EVENTOS for t in ("diaria", "semanal")]})
encab = pd.DataFrame({"hoja": ["Encajes sobre la vista de los FCI money market: base alrededor de los cuatro escalones",
                               f"Ventana de {VENT} meses a cada lado de la vigencia. Fondos MM en pesos con cartera CNV válida antes del anuncio.",
                               "Pesos nominales en millones; tasas y porcentajes en %. Fechas dd-mm-aaaa.", ""],
                      "contenido": ["", "", "", ""]})
orden = {"leeme": leeme, "eventos": fic, "exposicion": expo, "diccionario": dicc}
orden.update(hojas)

FMT = {"fecha": "dd-mm-yyyy", "fecha_dev": "dd-mm-yyyy", "semana": "dd-mm-yyyy", "cartera_al": "dd-mm-yyyy",
       "primera": "dd-mm-yyyy", "ultima": "dd-mm-yyyy", "pn": "#,##0.0", "flujo": "#,##0.0",
       "pn_pre": "#,##0.0", "rend_semana_neto": "0.000"}
ANCHO = {"fondo": 30, "gerente": 32, "fondo_cnv": 30, "fecha": 11, "fecha_dev": 11, "semana": 11,
         "cartera_al": 11, "primera": 11, "ultima": 11, "grupo": 7, "lfc": 8, "cod_cnv": 8}
linea = Border(bottom=Side(style="thin"))
with pd.ExcelWriter(XLSX, engine="openpyxl") as xw:
    for nom, df in orden.items():
        fila0 = len(encab) if nom == "leeme" else 0
        df.to_excel(xw, sheet_name=nom, index=False, startrow=fila0)
        ws = xw.sheets[nom]
        if nom == "leeme":
            for r, txt in enumerate(encab.hoja, 1):
                ws.cell(row=r, column=1, value=txt or None)
            ws["A1"].font = Font(bold=True, size=12)
        h = fila0 + 1
        for c in ws[h]:
            c.font = Font(bold=True)
            c.border = linea
            c.alignment = Alignment(horizontal="center" if nom not in ("leeme", "diccionario") else "left",
                                    vertical="center", wrap_text=True)
        if nom not in ("leeme",):
            ws.freeze_panes = ws.cell(row=h + 1, column=2 if nom == "eventos" else 1)
        texto = nom in ("leeme", "eventos", "diccionario")
        if not texto:
            ws.auto_filter.ref = f"A{h}:{get_column_letter(df.shape[1])}{h + len(df)}"
        for j, col in enumerate(df.columns, 1):
            L = get_column_letter(j)
            if texto:
                ancho = {"campo": 20, "hoja": 16, "variable": 26}.get(col, 48 if nom == "eventos" else 95)
            else:
                ancho = ANCHO.get(col, 11)
            ws.column_dimensions[L].width = ancho
            fmt = FMT.get(col)
            if fmt is None and pd.api.types.is_float_dtype(df[col]):
                fmt = "0.00"
            for c in ws[L][h:]:
                if fmt:
                    c.number_format = fmt
                if texto:
                    c.alignment = Alignment(wrap_text=True, vertical="top")
    xw.book.move_sheet("leeme", offset=-xw.book.index(xw.book["leeme"]))
print("guardado:", XLSX)
