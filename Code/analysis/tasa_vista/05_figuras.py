# Figuras del memo de tasa de la vista remunerada.
import pathlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

RAIZ = pathlib.Path(__file__).resolve().parents[3]
OUT = RAIZ / "Code/output/tasa_vista"

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "legend.fontsize": 8,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
    "xtick.direction": "out", "ytick.direction": "out", "xtick.major.width": 0.6,
    "ytick.major.width": 0.6, "lines.linewidth": 1.0, "legend.frameon": False,
    "savefig.dpi": 300, "savefig.bbox": "tight",
})

t = pd.read_csv(RAIZ / "Data/raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
r = pd.read_csv(OUT / "tasa_vista_resumen_dia.csv", parse_dates=["fecha_dev"]).set_index("fecha_dev")
r = r[r.n >= 20]
f = pd.read_parquet(OUT / "tasa_vista_fondo_dia.parquet")
f["spread_c"] = f.rv_c - f.pf_psf
q = f.groupby("fecha_dev").spread_c.quantile([.25, .5, .75]).unstack()
q = q[f.groupby("fecha_dev").size() >= 20]

MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
fmt_dia = matplotlib.ticker.FuncFormatter(lambda x, _: f"{mdates.num2date(x).day}-{MESES[mdates.num2date(x).month - 1]}")
fmt_mes = matplotlib.ticker.FuncFormatter(lambda x, _: f"{MESES[mdates.num2date(x).month - 1]}-{mdates.num2date(x).strftime('%y')}")

ENC = {"2024-04-15": "10%", "2024-05-15": "15%", "2024-11-01": "20%", "2025-08-01": "30%"}

def marcas(ax, desde, hasta, y):
    for d, lab in ENC.items():
        d = pd.Timestamp(d)
        if pd.Timestamp(desde) <= d <= pd.Timestamp(hasta):
            ax.axvline(d, color="0.35", lw=0.6, ls=(0, (4, 2)))
            ax.text(d, y, " " + lab, fontsize=7.5, va="top", ha="left", color="0.25")

# Figura 1. Niveles, mar a jun 2024
a, b = "2024-03-18", "2024-06-14"
fig, ax = plt.subplots(figsize=(6.2, 3.3))
x = t.loc[a:b]
ax.step(x.index, x.tpm, where="post", color="0.55", lw=0.9, ls=":", label="Tasa de política")
ax.plot(x.index, x.pf_psf, color="0.55", lw=1.0, label="Plazo fijo PSF (BCRA, serie 1191)")
ax.plot(x.index, x.vista_rem_psf, color="black", lw=1.1, label="Vista remunerada PSF (BCRA, serie 1196)")
y = r.loc[a:b]
ax.fill_between(y.index, y.p25, y.p75, color="0.85", lw=0, step=None, label="Revelada por fondo, rango intercuartil")
ax.plot(y.index, y.rv_c, color="black", lw=0.9, ls=(0, (3, 1.5)), marker="o", ms=1.8,
        label="Revelada por fondo, mediana")
marcas(ax, a, b, 99)
ax.set_ylabel("TNA (%)")
ax.set_ylim(20, 100)
ax.xaxis.set_major_formatter(fmt_dia)
ax.legend(loc="lower left", ncol=1)
fig.savefig(OUT / "fig1_niveles_2024.pdf"); fig.savefig(OUT / "fig1_niveles_2024.png")

# Figura 2. Diferencial vista menos plazo fijo, ene-2024 a sep-2025
a, b = "2024-02-01", "2025-09-30"
fig, ax = plt.subplots(figsize=(6.2, 3.0))
x = t.loc[a:b]
s = (x.vista_rem_psf - x.pf_psf)
ax.axhline(0, color="0.6", lw=0.5)
qq = q.loc[a:b].reindex(pd.bdate_range(a, b)).rolling(5, min_periods=3).median()
ax.fill_between(qq.index, qq[0.25], qq[0.75], color="0.87", lw=0, label="Revelada por fondo, rango intercuartil")
ax.plot(qq.index, qq[0.5], color="0.45", lw=0.9, label="Revelada por fondo, mediana")
ax.plot(s.index, s.rolling(5, min_periods=3).mean(), color="black", lw=1.0, label="Agregado BCRA (1196 menos 1191)")
marcas(ax, a, b, 14)
ax.set_ylabel("Vista menos plazo fijo PSF (p.p.)")
ax.set_ylim(-35, 15)
ax.xaxis.set_major_formatter(fmt_mes)
ax.legend(loc="lower center", bbox_to_anchor=(0.62, 0.02))
ax.text(1.0, -0.2, "Media móvil de 5 días hábiles. Líneas punteadas: alícuota de efectivo mínimo sobre la vista de FCI MM.",
        transform=ax.transAxes, ha="right", fontsize=7, color="0.3")
fig.savefig(OUT / "fig2_diferencial.pdf"); fig.savefig(OUT / "fig2_diferencial.png")

# Figura 3. Cambio en el diferencial por fondo el 15-abr-2024 (un día a cada lado)
# frente a la dispersión del mismo cambio en días sin evento
e = pd.Timestamp("2024-04-15")
rows = []
for cod, g in f.groupby("cod_cnv"):
    g = g.set_index("fecha_dev").spread_c.dropna()
    if (g.index < e).sum() < 1 or (g.index >= e).sum() < 1:
        continue
    d_ev = g[g.index >= e].iloc[0] - g[g.index < e].iloc[-1]
    dd = g.diff().loc["2024-06-03":"2024-10-15"]
    rows.append({"fondo": f.loc[f.cod_cnv == cod, "fondo"].iloc[0], "d": d_ev, "sd": dd.std(),
                 "pn": f.loc[f.cod_cnv == cod, "pn"].median()})
z = pd.DataFrame(rows).dropna().sort_values("d")
z = z[(z.pn >= z.pn.quantile(.25)) & (z.sd < 5)]  # fuera fondos chicos o con tasa revelada muy ruidosa
fig, ax = plt.subplots(figsize=(5.2, 0.16 * len(z) + 0.6))
yy = np.arange(len(z))
ax.errorbar(z.d, yy, xerr=1.96 * z.sd, fmt="o", ms=2.8, color="black", ecolor="0.6", elinewidth=0.7, capsize=0)
ax.axvline(0, color="0.6", lw=0.5)
agg = (t.vista_rem_psf - t.pf_psf)
ax.axvline(agg.loc["2024-04-15"] - agg.loc["2024-04-12"], color="black", lw=0.7, ls=(0, (4, 2)))
ax.set_yticks(yy); ax.set_yticklabels(z.fondo, fontsize=7)
ax.set_xlabel("Cambio en vista menos plazo fijo, 12-abr a 15-abr-2024 (p.p.)")
ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
fig.savefig(OUT / "fig3_fondos_15abr.pdf"); fig.savefig(OUT / "fig3_fondos_15abr.png")
z.to_csv(OUT / "fondos_15abr.csv", index=False)
print(z.round(2).to_string())
