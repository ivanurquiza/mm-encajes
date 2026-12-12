# Tasa de la vista remunerada revelada desde el fondo.
#
# El rendimiento bruto diario del fondo (VCP neto + honorarios) es el promedio
# ponderado de lo que devenga cada activo. Con la cartera semanal CNV como pesos:
#   y_ft = wv_f * rv_ft + wpf_f * rpf_ft + wc_f * rc_t + u_ft
# rpf_ft: el PF devenga la tasa pactada al constituirse, así que se aproxima con
#         el promedio móvil de la tasa de PF de PSF (serie 1196 no, 1191) de los
#         L días previos.
# rc_t:   caución a 1 día, aproximada con pases entre terceros a 1 día (serie 150)
#         o estimada en el corte transversal del día.
# Se despeja rv_ft. Alineación: el VCP de la fecha t devenga la tasa del día
# hábil anterior, que es la fecha que se usa para las series BCRA.
import pathlib
import numpy as np
import pandas as pd

RAIZ = pathlib.Path(__file__).resolve().parents[3]
P = RAIZ / "Data/processed/FondosCNV"
OUT = RAIZ / "Code/output/tasa_vista"
OUT.mkdir(parents=True, exist_ok=True)

DESDE, HASTA = "2024-01-15", "2025-09-30"
L_PF = 30  # días corridos de vida del PF

# tasas BCRA
t = pd.read_csv(RAIZ / "Data/raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
cal = pd.date_range(t.index.min(), t.index.max(), freq="D")
tc = t.reindex(cal).ffill()
# tasa de PF que devenga la cartera: promedio de las pactadas en los L días previos
tc["rpf_acc"] = tc["pf_psf"].rolling(L_PF, min_periods=20).mean()
tc["rpf_acc45"] = tc["pf_psf"].rolling(45, min_periods=30).mean()

# rendimiento bruto diario por fondo
d = pd.read_parquet(P / "panel_fondo_dia.parquet")
d = d[(d.fecha >= DESDE) & (d.fecha <= HASTA) & d.tna_bruta.notna()].copy()
d = d.sort_values(["cod_cnv", "fecha"])
d["fecha_dev"] = d.groupby("cod_cnv").fecha.shift(1).astype("datetime64[ns]")
d = d[d.dias.between(1, 4)].dropna(subset=["fecha_dev"])  # hasta fines de semana largos

# cartera semanal: lfc -> cod_cnv
s = pd.read_parquet(P / "panel_fondo_semana.parquet", columns=["cod_cnv", "lfc"]).dropna().drop_duplicates()
a = pd.read_parquet(P / "carteras_ancha.parquet")
a = a[a.cartera_valida == 1].merge(s, on="lfc", how="inner")
for c in ["pct_disponibilidades", "pct_plazo_fijo", "pct_plazo_fijo_uva", "pct_caucion", "pct_titulos",
          "pct_operaciones_plazo", "pct_cuotapartes_fci"]:
    a[c] = a[c].fillna(0) / 100
a["w_otro_plazo"] = (a.pct_operaciones_plazo - a.pct_plazo_fijo - a.pct_plazo_fijo_uva - a.pct_caucion).clip(lower=0)
a = a.rename(columns={"pct_disponibilidades": "wv", "pct_plazo_fijo": "wpf", "pct_caucion": "wc", "pct_titulos": "wt"})
a = a[["cod_cnv", "cartera_al", "wv", "wpf", "wc", "wt", "w_otro_plazo", "pct_plazo_fijo_uva", "pct_cuotapartes_fci"]]
a["cartera_al"] = pd.to_datetime(a.cartera_al).astype("datetime64[ns]")
a = a.sort_values("cartera_al")

d = pd.merge_asof(d.sort_values("fecha_dev"), a, left_on="fecha_dev", right_on="cartera_al",
                  by="cod_cnv", direction="backward", tolerance=pd.Timedelta(days=10))
d = d.dropna(subset=["wv"])
d["w_activos"] = d.wv + d.wpf + d.wc + d.wt + d.w_otro_plazo + d.pct_plazo_fijo_uva + d.pct_cuotapartes_fci
# muestra limpia: cartera que cierra, sin títulos ni otros plazos relevantes, vista con peso
# los pases colocadores (BYMA, MAE) se tratan como caución: mismo plazo y tasa parecida
d["wc"] = d.wc + d.w_otro_plazo
d = d[d.w_activos.between(0.95, 1.06) & (d.wt + d.pct_plazo_fijo_uva + d.pct_cuotapartes_fci < 0.03)
      & (d.wv >= 0.15)]

d = d.merge(tc[["rpf_acc", "rpf_acc45", "pases_terceros_1d", "vista_rem_psf", "pf_psf", "tpm", "badlar_priv"]],
            left_on="fecha_dev", right_index=True, how="left")

# (a) caución con serie 150
d["rv_a"] = (d.tna_bruta - d.wpf * d.rpf_acc - d.wc * d.pases_terceros_1d) / d.wv
# (b) PF a 45 días
d["rv_b"] = (d.tna_bruta - d.wpf * d.rpf_acc45 - d.wc * d.pases_terceros_1d) / d.wv

# (c) caución estimada: por día, MCO de (y - wpf*rpf) sobre wv y wc sin constante;
# el residuo del fondo se suma al coeficiente de la vista
def corte(g):
    yy = g.tna_bruta - g.wpf * g.rpf_acc
    X = g[["wv", "wc"]].to_numpy()
    if len(g) < 12:
        return pd.DataFrame({"rv_c": np.nan, "bv_t": np.nan, "bc_t": np.nan}, index=g.index)
    b, *_ = np.linalg.lstsq(X, yy.to_numpy(), rcond=None)
    e = yy.to_numpy() - X @ b
    return pd.DataFrame({"rv_c": b[0] + e / g.wv.to_numpy(), "bv_t": b[0], "bc_t": b[1]}, index=g.index)

cc = d.groupby("fecha_dev", group_keys=False).apply(corte)
d = d.join(cc)
d = d.sort_values(["cod_cnv", "fecha"])
d.to_parquet(OUT / "tasa_vista_fondo_dia.parquet")

# resumen diario: mediana entre fondos vs serie 1196
r = d.groupby("fecha_dev").agg(n=("rv_a", "size"), rv_a=("rv_a", "median"), rv_b=("rv_b", "median"),
                                rv_c=("rv_c", "median"), bv_t=("bv_t", "first"), bc_t=("bc_t", "first"),
                                p25=("rv_a", lambda x: x.quantile(.25)), p75=("rv_a", lambda x: x.quantile(.75)),
                                vista_psf=("vista_rem_psf", "first"), pf_psf=("pf_psf", "first"),
                                caucion=("pases_terceros_1d", "first"), tpm=("tpm", "first"))
r.to_csv(OUT / "tasa_vista_resumen_dia.csv")
print(d.cod_cnv.nunique(), "fondos;", len(d), "fondo-días")
pd.set_option("display.width", 250)
print(r.loc["2024-04-01":"2024-05-31"].round(2).to_string())
