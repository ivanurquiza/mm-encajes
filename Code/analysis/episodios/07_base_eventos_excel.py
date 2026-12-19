# Base en Excel alrededor de cuatro cambios de encaje sobre la vista de los FCI MM,
# para comparar fondos según su exposición previa a la vista.
# Nueve hojas: leeme (eventos, medidas de exposición, variables y por qué hay dos frecuencias)
# y, para abr24, may24, nov24 y dic25, una hoja diaria (fondo x día) y una semanal (fondo x semana)
# en formato largo, listas para regresiones. Ago-25 queda afuera: sin TPM y con el fin de las LEFI.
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
    "dic25": dict(norma="A 8355 y RG CNV 1092", anuncio="2025-11-20", vigencia="2025-12-01",
                  antes="43,5%", despues="40%", exp_desde=None, exp_hasta=None,
                  alcance="El encaje baja: la A 8355 quita el adicional de 3,5 p.p. a la vista de FCI MM, la "
                          "vista común, los precancelables, los pases y las cauciones tomadoras. El plazo fijo "
                          "tradicional lo conserva. Para el Grupo A el encaje de la vista de FCI pasa de 48,5 a 45%.",
                  cercanas="Mismo día: la RG CNV 1092 limita la caución a 20% del patrimonio de cada fondo, "
                           "sin plazo de adecuación. Es la otra medida simultánea y pega sobre los fondos con "
                           "más de 20% en caución (exceso_caucion20). 25-12: RG CNV 1096. 1-1-2026: nuevo "
                           "esquema de absorción del BCRA y reclasificación de grupos de bancos. No hay TPM "
                           "en este período: usar tasa_pases."),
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

# --- Medidas de exposición -------------------------------------------------------------
HOJAS = ["abr24", "may24", "nov24", "dic25"]
COSTO = {"abr24": "10 x 70 = 7,0", "may24": "5 x 40 = 2,0", "nov24": "5 x 35 = 1,8",
         "dic25": "-3,5 x 22 = -0,8 (tasa de pases)"}

def prom(x, pref):
    g = x.groupby("lfc").agg(v=("pct_disponibilidades", "mean"), pf=("pct_plazo_fijo", "mean"),
                             c=("pct_caucion", "mean"), ti=("pct_titulos", "mean"), n=("cartera_al", "size"))
    return g.add_prefix(pref)

def ult4(corte):
    c = pd.Timestamp(corte)
    x = a[(a.cartera_al < c) & (a.cartera_al >= c - pd.Timedelta(days=45))]
    return x.sort_values("cartera_al").groupby("lfc").tail(4)

def ult(corte):
    c = pd.Timestamp(corte)
    x = a[(a.cartera_al < c) & (a.cartera_al >= c - pd.Timedelta(days=21))]
    return x.sort_values("cartera_al").groupby("lfc").tail(1)

base_abr = prom(a[(a.cartera_al >= "2024-03-22") & (a.cartera_al <= "2024-04-05")], "")
base_abr = base_abr[base_abr.n >= 2].v.rename("exp_vista_abr24")
pre12 = prom(ult4("2024-03-12"), "")
pre12 = pre12[pre12.n >= 2].v.rename("exp_vista_pre12mar")

def exposiciones(f):
    main = (a[(a.cartera_al >= f["exp_desde"]) & (a.cartera_al <= f["exp_hasta"])]
            if f["exp_desde"] else ult4(f["anuncio"]))
    m = prom(main, "")
    m = m[m.n >= 2]
    e = pd.DataFrame({"exp_vista": m.v, "exp_pf": m.pf, "exp_caucion": m.c, "exp_titulos": m.ti})
    u4 = prom(ult4(f["anuncio"]), "")
    e["exp_vista_ult4"] = u4.v[u4.n >= 2]
    e["exp_vista_ult"] = ult(f["anuncio"]).set_index("lfc").pct_disponibilidades
    e = e.join(base_abr).join(pre12)
    e["exceso_caucion20"] = (e.exp_caucion - 20).clip(lower=0)
    e["exp_alta"] = (e.exp_vista > e.exp_vista.median()).astype(int)
    return e.reset_index().merge(cw, on="lfc").drop(columns="lfc")

EXPCOLS = ["exp_vista", "exp_vista_ult4", "exp_vista_ult", "exp_vista_abr24", "exp_vista_pre12mar",
           "exp_pf", "exp_caucion", "exceso_caucion20", "exp_titulos", "exp_alta"]

# diferencias diarias dentro del fondo, sobre el panel completo
d = d.join(t[["tpm", "pases_terceros_1d", "vista_rem_psf"]], on="fecha_dev")
g_ = d.groupby("cod_cnv")
d["d_rend_neto"] = g_.tna_neta.diff()
d["d_rend_bruto"] = g_.tna_bruta.diff()
d["d_tpm"] = g_.tpm.diff()
tw = t.tpm.shift(1).groupby(t.index.to_period("W-FRI").end_time.normalize()).mean()
s["tpm"] = s.semana.map(tw)
s["d_tpm"] = s.groupby("cod_cnv").tpm.diff()
s["d_rend_neto"] = s.groupby("cod_cnv").tna_neta.diff()

fichas, hojas, desc = [], {}, []
for ev in HOJAS:
    f = EVENTOS[ev]
    an, vig = pd.Timestamp(f["anuncio"]), pd.Timestamp(f["vigencia"])
    ini, fin = vig - pd.DateOffset(months=VENT), vig + pd.DateOffset(months=VENT)
    e = exposiciones(f)

    x = d[(d.fecha >= ini) & (d.fecha <= fin)].merge(e, on="cod_cnv")
    dias = np.sort(x.fecha_dev.dropna().unique())
    x["dia_rel"] = np.searchsorted(dias, x.fecha_dev.values) - np.searchsorted(dias, vig.to_datetime64())
    x.loc[x.fecha_dev.isna(), "dia_rel"] = np.nan
    x["post"] = (x.fecha_dev >= vig).astype(int)
    x["entre_anuncio_vigencia"] = ((x.fecha_dev >= an) & (x.fecha_dev < vig)).astype(int)
    x["atipico"] = (x.d_rend_bruto.abs() > 15).astype(int)
    x["pn"], x["flujo"] = x.pn / 1e6, x.flujo / 1e6
    x = x.rename(columns={"cod_cnv": "id_fondo", "tna_neta": "rend_neto", "tna_bruta": "rend_bruto",
                          "fee_medio": "honorarios", "pn": "patrimonio", "pases_terceros_1d": "tasa_pases",
                          "vista_rem_psf": "tasa_vista_bcra"})
    hojas[f"{ev}_diaria"] = x[["id_fondo", "fondo", "gerente", "fecha", "fecha_dev", "dia_rel", "post",
                               "entre_anuncio_vigencia"] + EXPCOLS +
                              ["rend_neto", "rend_bruto", "d_rend_neto", "d_rend_bruto", "atipico", "honorarios",
                               "patrimonio", "flujo", "flujo_pn", "dias", "tpm", "d_tpm", "tasa_pases",
                               "tasa_vista_bcra"]].sort_values(["id_fondo", "fecha"])

    w = s[(s.semana >= ini) & (s.semana <= fin + pd.Timedelta(days=6))].merge(e, on="cod_cnv")
    w["semana_rel"] = (w.semana - (vig + pd.Timedelta(days=(4 - vig.weekday()) % 7))).dt.days // 7
    w["post"] = (w.semana >= vig + pd.Timedelta(days=2)).astype(int)
    w["entre_anuncio_vigencia"] = ((w.semana >= an) & (w.post == 0)).astype(int)
    w["pn"], w["flujo"] = w.pn / 1e6, w.flujo / 1e6
    w = w.rename(columns={"cod_cnv": "id_fondo", "tna_neta": "rend_neto", "fee_medio": "honorarios",
                          "pn": "patrimonio", "rend_semana_neto": "rend_semana", "pct_disponibilidades": "vista",
                          "pct_plazo_fijo": "plazo_fijo", "pct_caucion": "caucion", "pct_titulos": "titulos"})
    hojas[f"{ev}_semanal"] = w[["id_fondo", "fondo", "gerente", "semana", "semana_rel", "post",
                                "entre_anuncio_vigencia"] + EXPCOLS +
                               ["rend_neto", "d_rend_neto", "rend_semana", "honorarios", "patrimonio", "flujo",
                                "flujo_pn", "vista", "plazo_fijo", "caucion", "titulos", "cartera_al", "tpm",
                                "d_tpm"]].sort_values(["id_fondo", "semana"])

    q = e.exp_vista.quantile([.25, .5, .75]).round(0).astype(int).tolist()
    fichas.append([ev, f["norma"], f"{an:%d-%m-%Y}", f"{vig:%d-%m-%Y}", f"{f['antes']} a {f['despues']}",
                   COSTO[ev], f["alcance"] + " " + f["cercanas"], f"{len(e)} fondos; {q[0]} / {q[1]} / {q[2]}"])
    desc.append((ev, e))
    print(f"{ev}: {len(e)} fondos, vista p25/p50/p75 {q}; diaria {len(x)}, semanal {len(w)}; "
          f"corr exp_vista con ult4 {e.exp_vista.corr(e.exp_vista_ult4):.2f}, con pre12mar {e.exp_vista.corr(e.exp_vista_pre12mar):.2f}")

for df in hojas.values():
    for c in ("id_fondo", "dia_rel", "semana_rel", "dias"):
        if c in df:
            df[c] = df[c].round().astype("Int64")

# --- Texto de la hoja leeme ------------------------------------------------------------
INTRO = ("Esta base sigue a los fondos money market en pesos alrededor de cuatro cambios del encaje sobre los depósitos "
         "a la vista que forman su cartera: tres subas (abril, mayo y noviembre de 2024) y una baja (diciembre de 2025). "
         "La pregunta es si los fondos que tenían más cartera en vista antes de cada cambio cambiaron más que el resto su rendimiento, sus flujos o su "
         f"composición. Cada evento cubre {VENT} meses antes y {VENT} meses después de la vigencia y tiene dos hojas: "
         "una diaria y una semanal. Las dos están en formato largo (una fila por fondo y día, o por fondo y semana) y "
         "traen el identificador del fondo, el tiempo relativo al evento, la dummy post, las medidas de exposición, "
         "los resultados y las tasas, así que se pueden usar directo en una regresión. El escalón de agosto de 2025 "
         "(20 a 40%) queda afuera: cae con el fin de las LEFI, cuando deja de haber tasa de política, y con otras "
         "cinco normas de encaje en seis semanas. En dic25 hay dos medidas el mismo día: la baja del encaje, con un "
         "costo menor a 1 p.p., y el tope de 20% a la caución de la CNV; por eso esas hojas se leen con las dos "
         "exposiciones, exp_vista para el encaje y exceso_caucion20 para el tope.")
EXPO = ("Todas las medidas de exposición son fijas dentro del evento y salen de las carteras semanales de la CNV "
        "anteriores al anuncio, en % del patrimonio. La principal es exp_vista. En abr24 es el promedio de las carteras "
        "del 22-3 al 5-4-2024, porque hasta el 18-3 el BCRA barría la vista de los fondos con pases y la cartera de "
        "marzo no refleja la posición normal; en may24, nov24 y dic25, el promedio de las últimas cuatro carteras en los 45 "
        "días previos al anuncio. Ejemplo: un fondo con 70, 64 y 68% en vista el 22-3, el 28-3 y el 5-4 tiene "
        "exp_vista = 67 en abr24. Las demás sirven para robustez: misma idea con otra ventana, otro instrumento o una "
        "foto fija previa a todo. Se exigen al menos dos carteras para las medidas que son promedios.")
EXPV = [
    ("exp_vista", "Principal. Abr24: promedio de las carteras del 22-3 al 5-4-2024. May24, nov24 y dic25: últimas cuatro carteras en los 45 días previos al anuncio."),
    ("exp_vista_ult4", "Últimas cuatro carteras en los 45 días previos al anuncio, en todos los eventos. En may24, nov24 y dic25 coincide con exp_vista; en abr24 mezcla carteras anteriores y posteriores al 18-3."),
    ("exp_vista_ult", "Última cartera antes del anuncio (hasta 21 días antes). Una sola foto, más ruidosa pero más cercana al evento."),
    ("exp_vista_abr24", "La exp_vista de abr24, repetida en todos los eventos. En may24 y nov24 es una exposición medida antes de cualquier encaje."),
    ("exp_vista_pre12mar", "Últimas cuatro carteras antes del 12-3-2024, antes de la baja de TPM y del fin de los pases. Correlación de 0,64 con la principal de abr24."),
    ("exp_pf, exp_caucion, exp_titulos", "Igual que exp_vista, para plazo fijo tradicional, caución colocadora y títulos. Sirven de placebo (caución y plazo fijo no cambian de encaje en abr24) o para filtrar fondos con títulos."),
    ("exceso_caucion20", "max(exp_caucion - 20, 0): puntos del patrimonio en caución por encima del tope de 20% que la RG CNV 1092 impuso el 1-12-2025. Es la exposición al tope en dic25; en los otros eventos no hay tope y queda solo como referencia."),
    ("exp_alta", "1 si exp_vista está por encima de la mediana de los fondos del evento; 0 si no. Para gráficos de dos grupos; para estimar conviene la continua."),
]
FREC = ("Hay una hoja diaria y otra semanal porque los datos nacen así. El rendimiento sale del valor de la cuotaparte, "
        "que la CNV publica todos los días; el efecto del encaje sobre el rendimiento se ve en uno o dos días y se "
        "mezcla en pocas semanas con las bajas de la tasa de política, así que hay que mirarlo en diario. La "
        "composición de la cartera (vista, plazo fijo, caución) solo existe una vez por semana, en la cartera que "
        "informa cada fondo; los flujos y los honorarios están en las dos. Pasar la cartera a diario repetiría el "
        "mismo dato siete días, y llevar el rendimiento a semanal promedia justo el salto que interesa.")
REG = ("Ejemplo de especificación. Diaria: d_rend_bruto sobre exp_vista x post con efectos fijos de id_fondo y de "
       "fecha, errores agrupados por id_fondo, sacando entre_anuncio_vigencia = 1 y atipico = 1; para separar la "
       "respuesta habitual a la tasa se agrega exp_vista x d_tpm con dos o tres rezagos. Semanal: vista, plazo_fijo, "
       "caucion o flujo_pn sobre exp_vista x post con efectos fijos de id_fondo y de semana. exp_vista está en % "
       "(0 a 100): dividir por 100 para leer el coeficiente como la diferencia entre un fondo con toda la cartera en "
       "vista y uno sin vista.")
NOTAS = ("Fuentes: planilla diaria y cartera semanal de la CNV, tasas diarias del BCRA (API de estadísticas) y las "
         "comunicaciones A citadas. Muestra: fondos money market en pesos con exp_vista definida. Limpieza: se "
         "descartaron 24 carteras con montos en pesos cargados como porcentaje y una cartera fechada en 2005. El "
         "rendimiento diario tiene días atípicos de algunos fondos (fin de mes, errores de carga); la columna atipico "
         "los marca y no se borraron. En may24 la exposición principal se mide después del primer escalón; para eso "
         "está exp_vista_abr24. Las ventanas de abr24 y may24 se superponen. En dic25 no hay tasa de política (tpm y "
         "d_tpm quedan vacías; usar tasa_pases) y exp_vista_abr24 y exp_vista_pre12mar son de veinte meses antes. Código: "
         "Code/analysis/episodios/07_base_eventos_excel.py del repo mm-encajes.")
VARS = [
    ("Ambas", "id_fondo", "Código numérico del fondo en la CNV. Para efectos fijos y clusters."),
    ("Ambas", "fondo, gerente", "Nombre del fondo y sociedad gerente."),
    ("Ambas", "post", "1 desde la vigencia del encaje. Diaria: rendimiento devengado desde ese día. Semanal: semanas con al menos tres días hábiles tratados."),
    ("Ambas", "entre_anuncio_vigencia", "1 entre el anuncio y la vigencia. Conviene sacarlos o tratarlos aparte."),
    ("Ambas", "exp_...", "Medidas de exposición: ver la tabla de arriba."),
    ("Ambas", "rend_neto", "Rendimiento neto de la cuotaparte, TNA en %: lo que cobra el cuotapartista (semanal: promedio de la semana)."),
    ("Ambas", "d_rend_neto", "Cambio de rend_neto respecto de la observación anterior del mismo fondo."),
    ("Ambas", "honorarios", "Honorarios de gerente y depositaria más gastos, % anual."),
    ("Ambas", "patrimonio", "Patrimonio neto del fondo, millones de pesos (semanal: último día)."),
    ("Ambas", "flujo", "Suscripciones menos rescates, millones de pesos (semanal: suma de la semana). No incluye rendimiento."),
    ("Ambas", "flujo_pn", "flujo como % del patrimonio del día o la semana anterior."),
    ("Ambas", "tpm", "Tasa de política monetaria, TNA %, del día en que se devenga el rendimiento (semanal: promedio)."),
    ("Ambas", "d_tpm", "Cambio de tpm respecto de la observación anterior del mismo fondo."),
    ("Diaria", "fecha, fecha_dev", "Día de la cotización y día hábil anterior. El rendimiento de fecha se devenga desde fecha_dev, y las tasas se toman de fecha_dev."),
    ("Diaria", "dia_rel", "Días hábiles respecto de la vigencia: 0 es el primer rendimiento que se devenga con el encaje nuevo."),
    ("Diaria", "rend_bruto, d_rend_bruto", "rend_neto + honorarios (lo que rinde la cartera) y su cambio diario."),
    ("Diaria", "atipico", "1 si el rendimiento bruto cambia más de 15 p.p. de un día al otro (errores de carga o fines de mes)."),
    ("Diaria", "dias", "Días corridos entre fecha_dev y fecha."),
    ("Diaria", "tasa_pases, tasa_vista_bcra", "Pases entre terceros a 1 día y vista remunerada de prestadores de servicios financieros, TNA %."),
    ("Semanal", "semana, semana_rel", "Viernes de cierre y semanas respecto de la que contiene la vigencia (0 = esa semana)."),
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
                    ws.cell(r, cc).border = Border(bottom=fino)
        ancho = [sum(ANCHOS[cols[i] - 1:((cols[i + 1] - 1) if i + 1 < len(cols) else 9)]) for i in range(len(vals))]
        ws.row_dimensions[r].height = 15 * max(len(str(v)) // max(a_ - 1, 1) + 1 for v, a_ in zip(vals, ancho))
    poner(fila[0], enc, True)
    fila[0] += 1
    for v in filas:
        poner(fila[0], v)
        fila[0] += 1
    for cc in range(2, 10):
        ws.cell(fila[0] - 1, cc).border = Border(bottom=fino)
    fila[0] += 1

titulo("Encaje sobre la vista de los FCI money market: base alrededor de cuatro cambios de encaje", 13)
fila[0] += 1
parrafo(INTRO)
titulo("1. Qué pasa en cada evento")
tabla(["Evento", "Norma", "Anuncio", "Vigencia", "Alícuota", "Costo aprox. (p.p.)",
       "Qué cubre y qué más cambió cerca", "Fondos; exp_vista p25 / p50 / p75"], fichas)
parrafo("El costo aproximado es la suba de la alícuota por la tasa de política vigente: lo que el banco deja de "
        "ganar por cada peso de vista del fondo, en puntos de tasa anual. Es el máximo que podría trasladarse al fondo.")
titulo("2. La exposición")
parrafo(EXPO)
tabla(["Variable", "Definición"], EXPV, span=[2, 4])
titulo("3. Por qué hay una hoja diaria y otra semanal")
parrafo(FREC)
titulo("4. Variables")
tabla(["Hoja", "Variable", "Definición"], VARS, span=[2, 3, 5])
titulo("5. Cómo correr una regresión")
parrafo(REG)
titulo("6. Fuentes, muestra y advertencias")
parrafo(NOTAS)

FMT = {"fecha": "dd-mm-yyyy", "fecha_dev": "dd-mm-yyyy", "semana": "dd-mm-yyyy", "cartera_al": "dd-mm-yyyy",
       "patrimonio": "#,##0.0", "flujo": "#,##0.0", "rend_semana": "0.000"}
ANCHO = {"fondo": 30, "gerente": 32, "fecha": 11, "fecha_dev": 11, "semana": 11, "cartera_al": 11, "id_fondo": 9}
for nom, df in hojas.items():
    h = wb.create_sheet(nom)
    h.append(list(df.columns))
    for r in df.itertuples(index=False):
        h.append([None if (v is pd.NA or (isinstance(v, float) and np.isnan(v))) else
                  (v.to_pydatetime() if isinstance(v, pd.Timestamp) else v) for v in r])
    for c in h[1]:
        c.font = Font(bold=True)
        c.border = Border(bottom=fino)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    h.row_dimensions[1].height = 30
    h.freeze_panes = "D2"
    h.auto_filter.ref = f"A1:{get_column_letter(df.shape[1])}{len(df) + 1}"
    for j, col in enumerate(df.columns, 1):
        L = get_column_letter(j)
        h.column_dimensions[L].width = ANCHO.get(col, 11)
        fmt = FMT.get(col) or ("0.00" if pd.api.types.is_float_dtype(df[col]) else None)
        if fmt:
            for c in h[L][1:]:
                c.number_format = fmt
wb.save(XLSX)
print("guardado:", XLSX, {k: v.shape for k, v in hojas.items()})
