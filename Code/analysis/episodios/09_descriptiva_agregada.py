# Descriptiva agregada, sin estimaciones: qué hace la cartera de todos los FCI MM en pesos
# alrededor de cada cambio del encaje sobre su vista. Semanal, ene-2023 a sep-2026.
# (a) composición ponderada por patrimonio, (b) montos nominales, (c) tasas del sistema.
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from comun import FD, CNV, OUT, fmt_mes

DESDE, HASTA = "2023-01-01", "2026-09-30"
ESC = [("2024-04-15", "10"), ("2024-05-15", "15"), ("2024-11-01", "20"), ("2025-08-01", "40"),
       ("2025-09-01", "43,5"), ("2025-12-01", "40"), ("2026-04-01", "40*")]
COMP = {"pct_disponibilidades": "Vista", "pct_plazo_fijo": "Plazo fijo", "pct_caucion": "Caución"}

lin = pd.read_parquet(CNV / "carteras_lineas.parquet")
mal = lin.loc[lin.pct > 100.5, ["lfc", "cartera_al"]].drop_duplicates()
mal = set(zip(mal.lfc.astype(str), mal.cartera_al.astype("datetime64[ns]")))

a = pd.read_parquet(CNV / "carteras_ancha.parquet")
a = a[(a.clasificacion_cnv == "Plazo Fijo") & (a.cartera_valida == 1)].drop_duplicates(["lfc", "cartera_al"])
a = a[[k not in mal for k in zip(a.lfc.astype(str), a.cartera_al.astype("datetime64[ns]"))]]
a = a.sort_values("cartera_al").drop_duplicates(["lfc", "semana"], keep="last")
a = a[(a.semana >= DESDE) & (a.semana <= HASTA)].copy()
a[list(COMP)] = a[list(COMP)].fillna(0)
a["otros"] = (100 - a[list(COMP)].sum(axis=1)).clip(lower=0)

cols = list(COMP) + ["otros"]
for c in cols:
    a["m_" + c] = a[c] / 100 * a.pn_cartera
g = a.groupby("semana").agg(pn=("pn_cartera", "sum"), fondos=("lfc", "nunique"),
                            **{c: ("m_" + c, "sum") for c in cols})
g = g[g.fondos >= 0.8 * g.fondos.rolling(8, min_periods=1).median()]   # semanas con cobertura incompleta
pct = 100 * g[cols].div(g.pn, axis=0)
pct.join(g[["pn", "fondos"]]).to_csv(OUT / "descriptiva_agregada_semanal.csv")

t = pd.read_csv(FD / "raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
t = t[(t.index >= DESDE) & (t.index <= HASTA)]
tw = t[["tpm", "vista_rem_psf", "pf_psf", "pases_terceros_1d"]].resample("W-FRI").mean()
# cuña de referencia: lo que el encaje le cuesta al banco por peso de vista, alícuota x tasa
ALIC = [("2023-01-01", 0), ("2024-04-15", 10), ("2024-05-15", 15), ("2024-11-01", 20), ("2025-08-01", 40),
        ("2025-09-01", 43.5), ("2025-12-01", 40)]
al = pd.Series({pd.Timestamp(f): v for f, v in ALIC}).reindex(t.index, method="ffill")
tw["alicuota"] = al.resample("W-FRI").mean()
tw["cuna"] = tw.alicuota / 100 * tw.pf_psf
tw.to_csv(OUT / "descriptiva_agregada_tasas.csv")

# antes y después de cada escalón: promedio de las 4 semanas previas y de las 4 posteriores
filas = []
for f, al in ESC:
    f = pd.Timestamp(f)
    pre = pct[(pct.index < f) & (pct.index >= f - pd.Timedelta(days=28))]
    post = pct[(pct.index >= f + pd.Timedelta(days=2)) & (pct.index < f + pd.Timedelta(days=30))]
    r = {"vigencia": f.date(), "alicuota": al}
    for c in cols:
        r[c + "_pre"], r[c + "_post"] = pre[c].mean(), post[c].mean()
    tp, tq = tw[(tw.index < f) & (tw.index >= f - pd.Timedelta(days=28))], tw[(tw.index >= f + pd.Timedelta(days=2)) & (tw.index < f + pd.Timedelta(days=30))]
    r["brecha_pf_vista_pre"] = (tp.pf_psf - tp.vista_rem_psf).mean()
    r["brecha_pf_vista_post"] = (tq.pf_psf - tq.vista_rem_psf).mean()
    filas.append(r)
T = pd.DataFrame(filas)
T.to_csv(OUT / "descriptiva_agregada_escalones.csv", index=False)
pd.set_option("display.width", 250)
print(T.round(1).to_string(index=False))

EST = {"pct_disponibilidades": ("black", "-"), "pct_plazo_fijo": ("0.45", (0, (4, 1.5))),
       "pct_caucion": ("0.45", ":"), "otros": ("0.75", "-")}
def marcas(ax, etiquetas=False):
    ax.axvspan(pd.Timestamp(DESDE), pd.Timestamp("2024-03-18"), color="0.93", lw=0)
    for f, al in ESC:
        ax.axvline(pd.Timestamp(f), color="0.3", lw=0.5, ls=(0, (4, 2)))
        if etiquetas:
            ax.text(pd.Timestamp(f), 1.01, al, transform=ax.get_xaxis_transform(), ha="center", va="bottom", fontsize=6.5)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(1, 7)))
    ax.xaxis.set_major_formatter(fmt_mes)

fig, axs = plt.subplots(3, 1, figsize=(6.4, 7.4), sharex=True)
ax = axs[0]
for c in cols:
    ax.plot(pct.index, pct[c], color=EST[c][0], ls=EST[c][1], lw=1.0, label=COMP.get(c, "Otros"))
marcas(ax, True)
ax.set_title("(a) Composición de la cartera agregada (% del patrimonio)", loc="left", pad=12)
ax.legend(ncol=4, loc="upper right", fontsize=7.5)
ax = axs[1]
for c in cols:
    ax.plot(g.index, g[c] / 1e12, color=EST[c][0], ls=EST[c][1], lw=1.0)
ax.plot(g.index, g.pn / 1e12, color="black", lw=0.5, label="Patrimonio total")
ax.set_yscale("log")
marcas(ax)
ax.set_title("(b) Montos (billones de pesos corrientes, escala logarítmica)", loc="left")
ax.legend(loc="lower right", fontsize=7.5)
ax = axs[2]
ax.plot(tw.index, tw.tpm, color="0.75", lw=1.0, label="Tasa de política")
ax.plot(tw.index, tw.pf_psf, color="0.45", ls=(0, (4, 1.5)), lw=1.0, label="Plazo fijo de PSF")
ax.plot(tw.index, tw.vista_rem_psf, color="black", lw=1.0, label="Vista remunerada de PSF")
marcas(ax)
ax.set_title("(c) Tasas del sistema (TNA, %)", loc="left")
ax.legend(loc="upper right", fontsize=7.5)
fig.tight_layout()
fig.savefig(OUT / "fig_descriptiva_agregada.pdf"); fig.savefig(OUT / "fig_descriptiva_agregada.png")

# acercamiento: 2024 y 2025-26, composición y brecha de tasas plazo fijo menos vista
fig, axs = plt.subplots(2, 2, figsize=(6.4, 4.6), sharex="col")
for j, (d0, d1) in enumerate([("2024-02-01", "2025-01-31"), ("2025-06-01", "2026-06-30")]):
    ax = axs[0, j]
    p = pct[(pct.index >= d0) & (pct.index <= d1)]
    for c in cols[:3]:
        ax.plot(p.index, p[c], color=EST[c][0], ls=EST[c][1], lw=1.0, label=COMP[c])
    for f, al in ESC:
        if d0 <= f <= d1:
            ax.axvline(pd.Timestamp(f), color="0.3", lw=0.5, ls=(0, (4, 2)))
            ax.text(pd.Timestamp(f), 1.01, al, transform=ax.get_xaxis_transform(), ha="center", va="bottom", fontsize=6.5)
    if j == 0:
        ax.axvspan(pd.Timestamp(d0), pd.Timestamp("2024-03-18"), color="0.93", lw=0)
        ax.legend(fontsize=7, loc="upper right")
    ax.set_title(f"({'ab'[j]}) Composición (% del PN)", loc="left", pad=12)
    ax = axs[1, j]
    q = tw[(tw.index >= d0) & (tw.index <= d1)]
    ax.plot(q.index, q.pf_psf - q.vista_rem_psf, color="black", lw=1.0, label="Observada")
    ax.plot(q.index, q.cuna, color="0.5", lw=1.0, ls=(0, (4, 1.5)), label="Alícuota x tasa de plazo fijo")
    if j == 0:
        ax.legend(fontsize=7, loc="upper right")
    for f, al in ESC:
        if d0 <= f <= d1:
            ax.axvline(pd.Timestamp(f), color="0.3", lw=0.5, ls=(0, (4, 2)))
    ax.axhline(0, color="0.5", lw=0.5)
    ax.set_title(f"({'cd'[j]}) Tasa de plazo fijo menos tasa de vista (p.p.)", loc="left")
    ax.set_ylim(bottom=-1)
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(fmt_mes)
fig.tight_layout()
fig.savefig(OUT / "fig_descriptiva_agregada_zoom.pdf"); fig.savefig(OUT / "fig_descriptiva_agregada_zoom.png")
