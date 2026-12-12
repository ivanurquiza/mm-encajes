# Figura de línea de tiempo regulatoria (encajes y tasas), 2019-2026.
import datetime as dt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Liberation Serif"],
    "font.size": 9, "axes.linewidth": 0.6, "xtick.major.width": 0.6,
    "ytick.major.width": 0.6, "xtick.direction": "out", "ytick.direction": "out",
    "legend.frameon": False, "legend.fontsize": 8, "mathtext.fontset": "stix",
})
D = lambda s: dt.datetime.strptime(s, "%Y-%m-%d")
FIN = "2026-12-01"

def step(pts, end=FIN):
    xs, ys = [], []
    for i, (d, v) in enumerate(pts):
        nxt = pts[i + 1][0] if i + 1 < len(pts) else end
        xs += [D(d), D(nxt)]; ys += [v, v]
    return xs, ys

fci_resto = [("2020-04-24", 0), ("2024-04-15", 10), ("2024-05-15", 15), ("2024-11-01", 20),
             ("2025-08-01", 40), ("2025-09-01", 43.5), ("2025-12-01", 40)]
fci_a = [("2025-08-19", 45), ("2025-09-01", 48.5), ("2025-12-01", 45), ("2026-04-01", 40)]
cauc = [("2023-01-27", 0), ("2024-05-15", 15), ("2024-11-01", 20), ("2025-08-01", 40),
        ("2025-09-01", 43.5), ("2025-12-01", 40)]
pf_a = [("2019-01-01", 35), ("2019-07-01", 32), ("2022-10-01", 25), ("2025-09-01", 28.5)]
psp = [("2022-01-01", 100), ("2022-09-22", 55)]
tpm = [("2020-03-10", 38), ("2022-01-07", 40), ("2022-03-23", 44.5), ("2022-04-18", 47),
       ("2022-05-12", 49), ("2022-06-16", 52), ("2022-07-28", 60), ("2022-08-12", 69.5),
       ("2022-09-16", 75), ("2023-03-17", 78), ("2023-04-21", 81), ("2023-04-28", 91),
       ("2023-05-16", 97), ("2023-08-15", 118), ("2023-10-13", 133), ("2023-12-19", 100),
       ("2024-03-12", 80), ("2024-04-12", 70), ("2024-04-26", 60), ("2024-05-03", 50),
       ("2024-05-15", 40), ("2024-11-01", 35), ("2024-12-06", 32), ("2025-01-31", 29)]
tmin = [("2020-04-20", 26.6), ("2020-06-01", 30), ("2020-08-01", 33.1), ("2020-11-18", 37),
        ("2022-01-07", 39), ("2022-03-23", 43.5), ("2022-04-18", 46), ("2022-05-12", 48),
        ("2022-06-16", 53), ("2022-07-28", 61), ("2022-08-12", 69.5), ("2022-09-16", 75),
        ("2023-03-17", 78), ("2023-04-21", 81), ("2023-04-28", 91), ("2023-05-16", 97),
        ("2023-08-15", 118), ("2023-10-17", 133), ("2023-12-19", 110)]

fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.6, 6.4), sharex=True,
                             gridspec_kw={"height_ratios": [1.25, 1], "hspace": 0.12})
for ax in (a1, a2):
    ax.spines[["top", "right"]].set_visible(False)
    # pases del BCRA con FCI (A 7579 a A 7977) y período LEFI (A 8060 al 10-7-2025)
    ax.axvspan(D("2022-08-16"), D("2024-03-18"), color="0.92", lw=0)
    ax.axvspan(D("2024-07-22"), D("2025-07-10"), facecolor="none", edgecolor="0.75",
               hatch="////", lw=0)

a1.plot(*step(psp, "2026-12-01"), color="0.55", lw=1.0, ls=(0, (5, 2, 1, 2)),
        label="PSP, porción no integrable con títulos")
a1.plot(*step(pf_a), color="0.45", lw=1.0, label="Plazo fijo hasta 29 días, Grupo A")
a1.plot(*step(fci_a, FIN), color="black", lw=1.0, ls=(0, (4, 2)),
        label="Vista de FCI MM, Grupo A")
a1.plot(*step(fci_resto), color="black", lw=1.4, label="Vista de FCI MM, resto de entidades")
a1.set_ylim(-3, 105); a1.set_ylabel("Encaje (%)")
a1.legend(loc="upper left", bbox_to_anchor=(0.0, 0.86), handlelength=2.6)
a1.text(0.0, 1.07, "(a) Alícuotas de efectivo mínimo", transform=a1.transAxes, ha="left")
a1.text(D("2022-10-25"), 72, "Pases BCRA\ncon FCI", fontsize=7.5, va="top", color="0.3")
a1.text(D("2024-07-30"), 72, "LEFI", fontsize=7.5, va="top", color="0.3")

a2.plot(*step(tpm, "2025-07-10"), color="black", lw=1.2, label="Tasa de política (TNA)")
a2.plot(*step(tmin, "2024-03-12"), color="0.5", lw=1.0, ls=(0, (4, 2)),
        label="Tasa mínima de plazo fijo, personas humanas")
a2.set_ylim(0, 140); a2.set_ylabel("Tasa (% TNA)")
a2.legend(loc="upper left", handlelength=2.6)
a2.text(0.0, 1.02, "(b) Tasa de política y tasa mínima de plazo fijo", transform=a2.transAxes)

ev = [("2022-01-01", "1"), ("2024-03-12", "2"), ("2024-04-15", "3"), ("2024-05-15", "4"),
      ("2024-11-01", "5"), ("2025-01-31", "6"), ("2025-08-01", "7"), ("2025-12-01", "8"),
      ("2026-04-01", "9"), ("2026-11-01", "10")]
for d, lab in ev:
    for ax in (a1, a2):
        ax.axvline(D(d), color="0.6", lw=0.4, zorder=0)
    a1.text(D(d), 106, lab, ha="center", va="bottom", fontsize=7, color="0.25")
a2.xaxis.set_major_locator(mdates.YearLocator())
a2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
a2.set_xlim(D("2019-01-01"), D("2026-12-31"))

for ext in ("pdf", "png"):
    fig.savefig(f"/mnt/project-files/regulacion/fig_cronologia_encajes.{ext}",
                bbox_inches="tight", dpi=300)
