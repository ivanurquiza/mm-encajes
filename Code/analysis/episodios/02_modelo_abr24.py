# Respuesta habitual a la TPM y efecto del encaje en el mismo modelo, datos diarios.
#   dy_it = a_i + d_t + sum_k b_k v_i dTPM_{t-k} + sum_e g_e v_i 1[t = e] + u_it
# y: rendimiento bruto anualizado del fondo (VCP + honorarios), fechado por día de devengamiento.
# v: proporción previa en vista (0 a 1), fija al 11-4-2024. d_t absorbe todo lo común del día.
# b se identifica en las bajas de TPM sin cambio de encaje; g en los días de encaje.
# Inferencia del g: errores agrupados por fondo y, además, inferencia por aleatorización
# poniendo el día del evento en cada día sin cambios de TPM ni de encaje.
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from comun import FD, CNV, GH, OUT

DESDE, HASTA = "2024-03-25", "2024-12-20"
import os
K = int(os.environ.get("K", 3))  # rezagos de la TPM
EVENTOS = {"e15abr": ("2024-04-15", 0.10 * 70), "e15may": ("2024-05-15", 0.05 * 40),
           "e01nov": ("2024-11-01", 0.05 * 35)}
# costo máximo del encaje en p.p. de tasa sobre la vista: alícuota adicional x TPM vigente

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
d["y_neto"] = d.tna_bruta - d.fee_medio
d["dy"] = d.groupby("lfc").tna_bruta.diff()
d["dy_neto"] = d.groupby("lfc").y_neto.diff()
d["tpm_dev"] = d.dev.map(tpm)
d["dtpm"] = d.groupby("lfc").tpm_dev.diff()
for k in range(1, K + 1):
    d[f"dtpm_l{k}"] = d.groupby("lfc").dtpm.shift(k)
d = d[(d.dev >= DESDE) & (d.dev <= HASTA)].dropna(subset=["dy", "dtpm"] + [f"dtpm_l{k}" for k in range(1, K + 1)])
d = d[d.dy.abs() < 15]
d["v"] = d.vista / 100
d["t"] = d.dev.dt.strftime("%Y%m%d")
for k in ["dtpm"] + [f"dtpm_l{k}" for k in range(1, K + 1)]:
    d[f"v_{k}"] = d.v * d[k]
dias = sorted(d.dev.unique())
sig = {dias[i]: dias[i + 1] for i in range(len(dias) - 1)}
for nom, (f, _) in EVENTOS.items():
    f = pd.Timestamp(f)
    d[nom] = d.v * (d.dev == f)
    d[nom + "_1"] = d.v * (d.dev == sig[f])   # día hábil siguiente

tp = "v_dtpm + " + " + ".join(f"v_dtpm_l{k}" for k in range(1, K + 1))
ev = " + ".join(f"{n} + {n}_1" for n in EVENTOS)

def estima(y, extra=""):
    f = f"{y} ~ {tp} + {ev}{extra} + C(lfc) + C(t)"
    return smf.ols(f, data=d).fit(cov_type="cluster", cov_kwds={"groups": d.lfc.astype("category").cat.codes})

res = {}
for y in ["dy", "dy_neto"]:
    m = estima(y)
    res[y] = m
    btpm = sum(m.params[c] for c in m.params.index if c.startswith("v_dtpm"))
    vb = m.cov_params().loc[[c for c in m.params.index if c.startswith("v_dtpm")],
                            [c for c in m.params.index if c.startswith("v_dtpm")]].values.sum()
    print(f"\n== {y}: N={int(m.nobs)}, fondos={d.lfc.nunique()}, días={d.t.nunique()}")
    print(f"respuesta diferencial a la TPM, suma t..t-{K}: {btpm:.3f} (ee {np.sqrt(vb):.3f}) p.p. por p.p. de TPM")
    for n, (f, costo) in EVENTOS.items():
        g0, g1 = m.params[n], m.params[n + "_1"]
        vg = m.cov_params().loc[[n, n + "_1"], [n, n + "_1"]].values.sum()
        print(f"{n}: g(t)={g0:.2f} g(t+1)={g1:.2f} suma={g0 + g1:.2f} (ee agrup. {np.sqrt(vg):.2f}); "
              f"costo {costo:.1f} p.p. -> traslado por p.p. de costo {-(g0 + g1) / costo:.2f}")

# Inferencia por aleatorización para la suma g(t)+g(t+1) del 15-4
tp_dias = set(d.loc[d.dtpm != 0, "dev"])
ev_dias = {pd.Timestamp(f) for f, _ in EVENTOS.values()}
malos = set()
for x in tp_dias | ev_dias:
    i = dias.index(x) if x in dias else None
    if i is not None:
        malos |= set(dias[max(0, i - 1): i + K + 2])
cand = [x for x in dias[:-1] if x not in malos and sig.get(x) not in malos]
m0 = res["dy"]
# residualizar una vez: dy y v x 1[dia] contra el resto es costoso; se reestima por día con FWL simple
r = d.copy()
r["res"] = m0.resid + m0.params["e15abr"] * r.e15abr + m0.params["e15abr_1"] * r.e15abr_1
placebo = []
for x in cand:
    for dd in (x, sig[x]):
        pass
    s = r[r.dev.isin([x, sig[x]])]
    # pendiente del residuo sobre v en los dos días, con constante por día
    b = []
    for dd, g in s.groupby("dev"):
        X = np.c_[np.ones(len(g)), g.v]
        b.append(np.linalg.lstsq(X, g.res, rcond=None)[0][1])
    placebo.append(sum(b))
placebo = np.array(placebo)
s15 = r[r.dev.isin([pd.Timestamp("2024-04-15"), sig[pd.Timestamp("2024-04-15")]])]
obs = sum(np.linalg.lstsq(np.c_[np.ones(len(g)), g.v], g.res, rcond=None)[0][1] for _, g in s15.groupby("dev"))
print(f"\nAleatorización (15-4 + día siguiente): observado {obs:.2f}; {len(placebo)} días placebo; "
      f"p bilateral {np.mean(np.abs(placebo) >= abs(obs)):.3f}; p unilateral {np.mean(placebo <= obs):.3f}; "
      f"desvío placebo {placebo.std():.2f}")

out = []
for y, m in res.items():
    for c in m.params.index:
        if c.startswith("v_") or c.startswith("e"):
            out.append((y, c, m.params[c], m.bse[c]))
pd.DataFrame(out, columns=["outcome", "coef", "est", "ee"]).to_csv(OUT / "modelo_abr24_coef.csv", index=False)
pd.DataFrame({"placebo": placebo}).to_csv(OUT / "modelo_abr24_placebo.csv", index=False)
