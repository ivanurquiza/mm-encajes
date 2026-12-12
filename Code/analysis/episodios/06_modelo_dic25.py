# Diciembre de 2025: A 8355 (baja 3,5 p.p. el encaje de la vista, caución tomadora y precancelables)
# y RG CNV 1092 (tope de 20% en cauciones), ambas vigentes el 1-12-2025.
#   dy_it = a_i + d_t + sum_k [b_k v_i + c_k w_i] dR_{t-k} + g_v v_i 1[t in E] + g_x x_i 1[t in E] + u_it
# v: vista previa; w: caución previa; x: exceso de caución sobre 20%; R: tasa de pases entre terceros a
# 1 día (serie 150), que reemplaza a la TPM porque desde jul-2025 no hay tasa de política formal.
# E: día de vigencia y el siguiente. Inferencia por aleatorización como en abr-24.
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from comun import FD, CNV, GH, OUT

K = 3
EV = pd.Timestamp("2025-12-01")
d = pd.read_parquet(CNV / "panel_fondo_dia.parquet")
cw = pd.read_csv(GH / "mm-encajes/Data/crosswalks/fondos_cnv_lfc.csv")[["cod_cnv", "lfc"]]
cw["lfc"] = cw.lfc.astype(str)
e = pd.read_csv(OUT / "exposicion_fija.csv", dtype={"lfc": str})
e = e[e.episodio == "dic25"]
t = pd.read_csv(FD / "raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
R = t.pases_terceros_1d.reindex(pd.date_range("2025-06-01", "2026-06-30")).ffill()

d = d.merge(cw, on="cod_cnv").merge(e[["lfc", "vista", "cauc", "exc_cauc", "tit"]], on="lfc")
d = d[(d.tit < 3) & d.tna_bruta.notna()].sort_values(["lfc", "fecha"])
d["dev"] = d.groupby("lfc").fecha.shift(1)
d["dy"] = d.groupby("lfc").tna_bruta.diff()
d["R"] = d.dev.map(R)
d["dR"] = d.groupby("lfc").R.diff()
for k in range(1, K + 1):
    d[f"dR_l{k}"] = d.groupby("lfc").dR.shift(k)
d = d[(d.dev >= "2025-09-15") & (d.dev <= "2026-02-27")].dropna(subset=["dy", "dR", f"dR_l{K}"])
d = d[d.dy.abs() < 15]
d["v"], d["w"], d["x"] = d.vista / 100, d.cauc / 100, d.exc_cauc / 100
d["t"] = d.dev.dt.strftime("%Y%m%d")
lags = ["dR"] + [f"dR_l{k}" for k in range(1, K + 1)]
for l in lags:
    d[f"v_{l}"] = d.v * d[l]; d[f"w_{l}"] = d.w * d[l]
dias = sorted(d.dev.unique()); i0 = dias.index(EV)
E = [dias[i0], dias[i0 + 1]]
d["gv"] = d.v * d.dev.isin(E); d["gx"] = d.x * d.dev.isin(E)
rhs = " + ".join(f"v_{l} + w_{l}" for l in lags)
m = smf.ols(f"dy ~ {rhs} + gv + gx + C(lfc) + C(t)", data=d).fit(
    cov_type="cluster", cov_kwds={"groups": d.lfc.astype("category").cat.codes})
print(f"N={int(m.nobs)}, fondos={d.lfc.nunique()}, días={d.t.nunique()}")
print(f"vista x evento: {m.params.gv:.2f} (ee {m.bse.gv:.2f}); exceso x evento: {m.params.gx:.2f} (ee {m.bse.gx:.2f})")
print("corr v-x en la muestra:", round(d.groupby("lfc")[["v", "x"]].first().corr().iloc[0, 1], 2))

# aleatorización: mismo par de regresores en cada par de días sin evento ni fin/inicio de mes
r = d.copy()
r["res"] = m.resid + m.params.gv * r.gv + m.params.gx * r.gx
mes_borde = {x for x in dias if x.day <= 2 or x.day >= 29}
pl = []
for i in range(len(dias) - 1):
    if abs(i - i0) <= 3 or dias[i] in mes_borde or dias[i + 1] in mes_borde:
        continue
    s = r[r.dev.isin(dias[i:i + 2])]
    bb = np.zeros(2)
    for _, g in s.groupby("dev"):
        X = np.c_[np.ones(len(g)), g.v, g.x]
        bb += np.linalg.lstsq(X, g.res, rcond=None)[0][1:]
    pl.append(bb)
pl = np.array(pl)
s = r[r.dev.isin(E)]
ob = sum(np.linalg.lstsq(np.c_[np.ones(len(g)), g.v, g.x], g.res, rcond=None)[0][1:] for _, g in s.groupby("dev"))
print(f"aleatorización ({len(pl)} pares de días): vista obs {ob[0]:.2f}, p bilateral {np.mean(np.abs(pl[:, 0]) >= abs(ob[0])):.2f}, "
      f"desvío {pl[:, 0].std():.2f}; exceso obs {ob[1]:.2f}, p {np.mean(np.abs(pl[:, 1]) >= abs(ob[1])):.2f}, desvío {pl[:, 1].std():.2f}")
print("Nota: el 1-12 es inicio de mes; la aleatorización excluye bordes de mes, así que el p es optimista.")
pd.DataFrame({"coef": m.params.index, "est": m.params.values, "ee": m.bse.values}).query(
    "coef.str.startswith('v_') or coef.str.startswith('w_') or coef in ['gv','gx']", engine="python").to_csv(
    OUT / "modelo_dic25_coef.csv", index=False)
