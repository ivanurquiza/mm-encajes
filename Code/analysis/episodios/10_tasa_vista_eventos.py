# Tasa de la vista remunerada y del plazo fijo de prestadores de servicios financieros (BCRA,
# series 1196 y 1191) alrededor de cada cambio del encaje. Diario, 30 días hábiles a cada lado.
# Solo descriptivo: niveles arriba, brecha plazo fijo menos vista abajo.
import pandas as pd
import matplotlib.pyplot as plt
from comun import FD, OUT, MESES

EV = [("15-4-2024", "2024-04-11", "2024-04-15", "0 a 10%"), ("15-5-2024", "2024-05-02", "2024-05-15", "10 a 15%"),
      ("1-11-2024", "2024-10-17", "2024-11-01", "15 a 20%"), ("1-8-2025", "2025-07-17", "2025-08-01", "20 a 40%"),
      ("1-12-2025", "2025-11-20", "2025-12-01", "43,5 a 40%")]
H = 30
t = pd.read_csv(FD / "raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
t = t[["vista_rem_psf", "pf_psf", "tpm", "pases_terceros_1d"]].dropna(subset=["vista_rem_psf", "pf_psf"])
t["brecha"] = t.pf_psf - t.vista_rem_psf

fig, axs = plt.subplots(2, 5, figsize=(9.6, 4.2), sharex=True)
filas = []
for j, (nom, an, vg, al) in enumerate(EV):
    i0 = t.index.searchsorted(pd.Timestamp(vg))
    x = t.iloc[i0 - H: i0 + H + 1].copy()
    x["k"] = range(-H, len(x) - H)
    ka = t.index.searchsorted(pd.Timestamp(an)) - i0
    hay_tpm = x.tpm.notna().all()      # desde el 10-7-2025 no hay tasa de política: pases a 1 día
    ref = x.tpm if hay_tpm else x.pases_terceros_1d
    ax = axs[0, j]
    ax.plot(x.k, ref, color="0.75", lw=1.0, label="Tasa de política" if hay_tpm else "Pases 1 día")
    ax.plot(x.k, x.pf_psf, color="0.45", lw=1.0, ls=(0, (4, 1.5)), label="Plazo fijo")
    ax.plot(x.k, x.vista_rem_psf, color="black", lw=1.0, label="Vista")
    ax.set_title(f"{nom}\n{al}", loc="left", fontsize=8)
    ax.legend(fontsize=6, loc="best")
    ab = axs[1, j]
    ab.plot(x.k, x.brecha, color="black", lw=1.0)
    ab.set_xlabel("días hábiles")
    for a_ in (ax, ab):
        a_.axvline(0, color="0.3", lw=0.6, ls=(0, (4, 2)))
        a_.axvline(ka, color="0.6", lw=0.6, ls=":")
    pre, post = x[(x.k >= ka - 10) & (x.k < ka)], x[(x.k >= 0) & (x.k <= 10)]
    filas.append({"evento": nom, "vista_pre": pre.vista_rem_psf.mean(), "vista_post": post.vista_rem_psf.mean(),
                  "pf_pre": pre.pf_psf.mean(), "pf_post": post.pf_psf.mean(),
                  "brecha_pre": pre.brecha.mean(), "brecha_post": post.brecha.mean(),
                  "brecha_post_11_30": x[x.k > 10].brecha.mean()})
axs[0, 0].set_ylabel("TNA, %")
axs[1, 0].set_ylabel("Plazo fijo menos vista, p.p.")
fig.tight_layout()
fig.savefig(OUT / "fig_tasa_vista_eventos.pdf"); fig.savefig(OUT / "fig_tasa_vista_eventos.png")
T = pd.DataFrame(filas)
T.to_csv(OUT / "tasa_vista_eventos.csv", index=False)
print(T.round(1).to_string(index=False))
