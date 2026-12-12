# Tres meses antes y después de cada episodio: fondos con alta y baja exposición previa
# (tercil superior e inferior de la vista fija al anuncio). Mediana entre fondos por semana.
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import matplotlib.dates as mdates
from comun import OUT, EPIS, MESES

p = pd.read_parquet(OUT / "panel_fondo_semana_exp.parquet")
p = p.sort_values(["lfc", "semana"])
p["y_neto"] = p.tna_bruta - p.fee_medio
p["flujo_pn"] = 100 * p.flujo / p.groupby("lfc").pn.shift(1)
for c in ["pct_disponibilidades", "pct_plazo_fijo", "pct_caucion"]:
    p[c] = p[c].where(p.cartera_valida == 1)

MARCAS = {
    "abr24": [("2024-03-12", "TPM, fin tasa mín."), ("2024-03-18", "fin pases FCI"), ("2024-04-11", "TPM"),
              ("2024-04-15", "encaje 10%"), ("2024-04-25", "TPM"), ("2024-05-14", "TPM"),
              ("2024-05-15", "encaje 15%")],
    "dic25": [("2025-12-01", "A 8355 y RG 1092"), ("2025-12-25", "RG 1096"), ("2026-01-01", "reclasif. grupos")],
}
VENT = {"abr24": ("2024-01-12", "2024-07-19"), "dic25": ("2025-09-01", "2026-03-06")}
PANELES = [("y_neto", "(a) Rendimiento neto (TNA, %)"), ("fee_medio", "(b) Honorarios (% anual)"),
           ("flujo_pn", "(c) Flujo neto / patrimonio (%, semanal)"), ("pct_disponibilidades", "(d) Vista (% de la cartera)"),
           ("pct_plazo_fijo", "(e) Plazo fijo (% de la cartera)"), ("pct_caucion", "(f) Caución (% de la cartera)")]

for ep, (a, b) in VENT.items():
    x = p[(p.semana >= a) & (p.semana <= b) & p[f"terc_vista_{ep}"].notna()]
    if ep == "abr24":
        x = x[x.pct_titulos.fillna(0).groupby(x.lfc).transform("mean") < 10]
    # panel balanceado: fondos presentes en 90% de las semanas; huecos cortos con el último dato
    x = x.copy()
    cob = x.groupby("lfc").semana.transform("size") / x.semana.nunique()
    x = x[cob >= 0.9]
    cols = [c for c, _ in PANELES if c != "flujo_pn"]
    x[cols] = x.groupby("lfc")[cols].ffill(limit=2)
    g = x.groupby(["semana", f"terc_vista_{ep}"])[[c for c, _ in PANELES]].median().unstack()
    n = x.groupby(f"terc_vista_{ep}").lfc.nunique()
    fig, axs = plt.subplots(3, 2, figsize=(6.4, 6.6), sharex=True)
    for ax, (c, tit) in zip(axs.flat, PANELES):
        ax.plot(g.index, g[(c, 3)], color="black", lw=1.0, label=f"Alta exposición (tercil superior, {n[3]} fondos)")
        ax.plot(g.index, g[(c, 1)], color="0.5", lw=1.0, ls=(0, (4, 1.5)),
                label=f"Baja exposición (tercil inferior, {n[1]} fondos)")
        for f, lab in MARCAS[ep]:
            f = pd.Timestamp(f)
            enc = "encaje" in lab or "8355" in lab
            ax.axvline(f, color="0.3" if enc else "0.7", lw=0.6 if enc else 0.5,
                       ls=(0, (4, 2)) if enc else ":")
        ax.set_title(tit, loc="left")
        ax.xaxis.set_major_locator(mdates.MonthLocator())
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
            lambda v, _: MESES[mdates.num2date(v).month - 1]))
    h, l = axs[0, 0].get_legend_handles_labels()
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.legend(h, l, loc="lower center", ncol=2, fontsize=7.5)
    fig.savefig(OUT / f"fig_ventana_{ep}.pdf"); fig.savefig(OUT / f"fig_ventana_{ep}.png")
    # tabla de diferencias promedio alta menos baja, pre y post
    pre = x[x.semana < EPIS[ep]["anuncio"]]; post = x[x.semana >= EPIS[ep]["vigencia"]]
    def dif(z, c):
        m = z.groupby(["lfc", f"terc_vista_{ep}"])[c].mean().groupby(level=1).mean()
        return m.get(3, np.nan) - m.get(1, np.nan)
    print(ep, {c: (round(dif(pre, c), 2), round(dif(post, c), 2)) for c, _ in PANELES})
