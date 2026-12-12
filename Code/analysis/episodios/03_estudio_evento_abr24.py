# Estudio de evento diario alrededor del 15-4-2024, neto de la respuesta habitual a la TPM.
# Paso 1: b_k de la respuesta diferencial a la TPM sale del modelo 02 (días fuera de los eventos).
# Paso 2: r_it = dy_it - sum_k b_k v_i dTPM_{t-k}; para cada día, pendiente de r sobre v con constante
#         (la constante es el efecto fijo del día). g_h es esa pendiente el día 15-4 + h.
# Paso 3: se acumula g desde h = 0 (y hacia atrás para h < 0). La banda no es un error estándar
#         analítico: son los percentiles 5 y 95 de la misma suma acumulada empezando en cada día
#         hábil de 2024 sin cambio de TPM ni de encaje (inferencia por aleatorización).
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from comun import FD, CNV, GH, OUT

K, H0, H1 = 3, -10, 15
EV = pd.Timestamp("2024-04-15")
coef = pd.read_csv(OUT / "modelo_abr24_coef.csv")
b = coef[(coef.outcome == "dy") & coef.coef.str.startswith("v_dtpm")].set_index("coef").est

d = pd.read_parquet(CNV / "panel_fondo_dia.parquet")
cw = pd.read_csv(GH / "mm-encajes/Data/crosswalks/fondos_cnv_lfc.csv")[["cod_cnv", "lfc"]]
cw["lfc"] = cw.lfc.astype(str)
e = pd.read_csv(OUT / "exposicion_fija.csv", dtype={"lfc": str})
e = e[e.episodio == "abr24"]
t = pd.read_csv(FD / "raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
tpm = t.tpm.reindex(pd.date_range("2023-12-01", "2025-01-31")).ffill()
d = d.merge(cw, on="cod_cnv").merge(e[["lfc", "vista", "tit"]], on="lfc")
d = d[(d.tit < 3) & d.tna_bruta.notna()].sort_values(["lfc", "fecha"])
d["dev"] = d.groupby("lfc").fecha.shift(1)
d["dy"] = d.groupby("lfc").tna_bruta.diff()
d["tpm_dev"] = d.dev.map(tpm)
d["dtpm"] = d.groupby("lfc").tpm_dev.diff()
for k in range(1, K + 1):
    d[f"dtpm_l{k}"] = d.groupby("lfc").dtpm.shift(k)
d = d[(d.dev >= "2024-03-20") & (d.dev <= "2024-12-20")].dropna(subset=["dy", "dtpm", f"dtpm_l{K}"])
d = d[d.dy.abs() < 15]
d["v"] = d.vista / 100
d["r"] = d.dy - d.v * (b["v_dtpm"] * d.dtpm + sum(b[f"v_dtpm_l{k}"] * d[f"dtpm_l{k}"] for k in range(1, K + 1)))

def pendiente(g):
    X = np.c_[np.ones(len(g)), g.v]
    return np.linalg.lstsq(X, g.r, rcond=None)[0][1]
s = d.groupby("dev").apply(pendiente, include_groups=False)
s = s[d.groupby("dev").size() >= 25]
dias = list(s.index)
i0 = dias.index(EV)

def acumula(i):
    out = {}
    for h in range(H0, H1 + 1):
        if not (0 <= i + h < len(dias)):
            return None
        if h >= 0:
            out[h] = s.iloc[i: i + h + 1].sum()
        else:
            out[h] = -s.iloc[i + h + 1: i].sum()
    return out

obs = pd.Series(acumula(i0))
# días de arranque placebo: sin TPM ni encaje en la ventana [h0, h1] alrededor
tpm_dias = set(d.loc[d.dtpm != 0, "dev"]) | {pd.Timestamp(x) for x in ["2024-04-15", "2024-05-15", "2024-11-01"]}
plac = []
for i in range(len(dias)):
    if abs(i - i0) <= H1:
        continue
    lo, hi = max(0, i + H0), min(len(dias), i + H1 + 1)
    if any(x in tpm_dias for x in dias[lo:i + 4]):   # sin TPM ni encaje en [h0, +3]
        continue
    a = acumula(i)
    if a:
        plac.append(pd.Series(a))
P = pd.DataFrame(plac)
r = pd.DataFrame({"h": obs.index, "fecha": [dias[i0 + h] for h in obs.index], "g": [s.iloc[i0 + h] for h in obs.index],
                  "acum": obs.values, "p05": P.quantile(.05).values, "p95": P.quantile(.95).values,
                  "p_unilateral": [(P[h] <= obs[h]).mean() for h in obs.index]})
r.to_csv(OUT / "estudio_evento_abr24.csv", index=False)
print(len(P), "arranques placebo")
print(r.assign(fecha=r.fecha.dt.strftime("%d-%m")).round(2).to_string(index=False))

fig, ax = plt.subplots(figsize=(6.2, 3.0))
ax.axhline(0, color="0.6", lw=0.5)
ax.fill_between(r.h, r.p05, r.p95, color="0.88", lw=0, label="Percentiles 5 a 95 en días sin eventos")
ax.plot(r.h, r.acum, color="black", marker="o", ms=2.2, lw=0.9, label="15-4-2024")
ax.axvline(-0.5, color="0.35", lw=0.6, ls=(0, (4, 2)))
for f, lab in [("2024-04-11", "TPM 80 a 70"), ("2024-04-25", "TPM 70 a 60"), ("2024-05-02", "TPM 60 a 50")]:
    x = dias.index(pd.Timestamp(f)) - i0
    ax.axvline(x, color="0.6", lw=0.5, ls=":")
    ax.text(x + 0.2, ax.get_ylim()[0] + 0.3, lab, fontsize=7, color="0.35", rotation=90, va="bottom")
ax.set_xlabel("Días hábiles desde el 15-4-2024 (fecha de devengamiento)")
ax.set_ylabel("Diferencia acumulada, 100% vista\nmenos 0% vista (p.p. de TNA bruta)")
ax.set_xlim(H0 - 0.5, H1 + 0.5)
ax.legend(loc="upper left", fontsize=7.5)
fig.savefig(OUT / "fig_evento_abr24.pdf"); fig.savefig(OUT / "fig_evento_abr24.png")
