# Sensibilidad de la tasa de la vista revelada por fondo (memo del 5-dic) al supuesto sobre
# la tasa que devenga el plazo fijo. Se repite la construcción de tasa_vista/02 cambiando
# (i) la ventana del promedio móvil de tasas pactadas (0 = tasa del día, 15, 30, 45, 60 días)
# y (ii) la serie de tasa de PF (PSF, total a 30 días, BADLAR bancos privados).
# Para cada variante: ajuste contra la serie BCRA 1196 (mar a jun 2024) y cambio del 15-4.
import numpy as np
import pandas as pd
from comun import FD, CNV, OUT

t = pd.read_csv(FD / "raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
tc = t.reindex(pd.date_range(t.index.min(), t.index.max(), freq="D")).ffill()

d = pd.read_parquet(CNV / "panel_fondo_dia.parquet")
d = d[(d.fecha >= "2024-02-01") & (d.fecha <= "2024-07-15") & d.tna_bruta.notna()].sort_values(["cod_cnv", "fecha"])
d["fecha_dev"] = d.groupby("cod_cnv").fecha.shift(1).astype("datetime64[ns]")
d = d[d.dias.between(1, 4)].dropna(subset=["fecha_dev"])
s = pd.read_parquet(CNV / "panel_fondo_semana.parquet", columns=["cod_cnv", "lfc"]).dropna().drop_duplicates()
a = pd.read_parquet(CNV / "carteras_ancha.parquet")
a = a[a.cartera_valida == 1].merge(s, on="lfc", how="inner")
for c in ["pct_disponibilidades", "pct_plazo_fijo", "pct_plazo_fijo_uva", "pct_caucion", "pct_titulos",
          "pct_operaciones_plazo", "pct_cuotapartes_fci"]:
    a[c] = a[c].fillna(0) / 100
a["w_otro"] = (a.pct_operaciones_plazo - a.pct_plazo_fijo - a.pct_plazo_fijo_uva - a.pct_caucion).clip(lower=0)
a = a.rename(columns={"pct_disponibilidades": "wv", "pct_plazo_fijo": "wpf", "pct_caucion": "wc", "pct_titulos": "wt"})
a["cartera_al"] = pd.to_datetime(a.cartera_al).astype("datetime64[ns]")
a = a[["cod_cnv", "cartera_al", "wv", "wpf", "wc", "wt", "w_otro", "pct_plazo_fijo_uva", "pct_cuotapartes_fci"]].sort_values("cartera_al")
d = pd.merge_asof(d.sort_values("fecha_dev"), a, left_on="fecha_dev", right_on="cartera_al", by="cod_cnv",
                  direction="backward", tolerance=pd.Timedelta(days=10)).dropna(subset=["wv"])
d["wact"] = d.wv + d.wpf + d.wc + d.wt + d.w_otro + d.pct_plazo_fijo_uva + d.pct_cuotapartes_fci
d["wc"] = d.wc + d.w_otro
d = d[d.wact.between(0.95, 1.06) & (d.wt + d.pct_plazo_fijo_uva + d.pct_cuotapartes_fci < 0.03) & (d.wv >= 0.15)]
d = d.merge(tc[["pases_terceros_1d", "vista_rem_psf", "pf_psf"]], left_on="fecha_dev", right_index=True)

def corte(g, rpf):
    yy = g.tna_bruta - g.wpf * g[rpf]
    X = g[["wv", "wc"]].to_numpy()
    if len(g) < 12:
        return pd.Series(np.nan, index=g.index)
    b = np.linalg.lstsq(X, yy.to_numpy(), rcond=None)[0]
    return pd.Series(b[0] + (yy.to_numpy() - X @ b) / g.wv.to_numpy(), index=g.index)

filas = []
for serie in ["pf_psf", "pf30_total", "badlar_priv"]:
    for L in [0, 15, 30, 45, 60]:
        r = tc[serie] if L == 0 else tc[serie].rolling(L, min_periods=int(L * 0.6)).mean()
        d["rpf"] = d.fecha_dev.map(r)
        for version in ["caucion_150", "caucion_estimada"]:
            if version == "caucion_150":
                d["rv"] = (d.tna_bruta - d.wpf * d.rpf - d.wc * d.pases_terceros_1d) / d.wv
            else:
                d["rv"] = d.groupby("fecha_dev", group_keys=False).apply(lambda g: corte(g, "rpf"))
            m = d.groupby("fecha_dev").agg(rv=("rv", "median"), b1196=("vista_rem_psf", "first"), n=("rv", "size"))
            m = m[m.n >= 20]
            w = m.loc["2024-03-12":"2024-06-30"]
            sp = d.assign(sp=d.rv - d.pf_psf).groupby("fecha_dev").sp.median()
            filas.append({"serie_pf": serie, "ventana_dias": L, "caucion": version,
                          "corr_niveles": w.rv.corr(w.b1196), "corr_dif": w.rv.diff().corr(w.b1196.diff()),
                          "dif_media": (w.rv - w.b1196).mean(), "eam": (w.rv - w.b1196).abs().mean(),
                          "cambio_vista_12a15abr": m.rv.get(pd.Timestamp("2024-04-15")) - m.rv.get(pd.Timestamp("2024-04-12")),
                          "cambio_spread_12a15abr": sp.get(pd.Timestamp("2024-04-15")) - sp.get(pd.Timestamp("2024-04-12"))})
r = pd.DataFrame(filas)
r.to_csv(OUT / "sensibilidad_tasa_vista.csv", index=False)
pd.set_option("display.width", 200)
print(r.round(2).to_string(index=False))
