# Rutas y estilo comunes. RAIZ es la raíz del repo; los datos se leen de Data/ (raw y processed son enlaces locales).
import os, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

RAIZ = pathlib.Path(__file__).resolve().parents[3]
FD = RAIZ / "Data"
CNV = FD / "processed/FondosCNV"
OUT = pathlib.Path(os.environ.get("OUT", RAIZ / "Code/output/episodios"))
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "legend.fontsize": 8,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
    "xtick.direction": "out", "ytick.direction": "out", "xtick.major.width": 0.6,
    "ytick.major.width": 0.6, "lines.linewidth": 1.0, "legend.frameon": False,
    "savefig.dpi": 300, "savefig.bbox": "tight",
})
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
fmt_mes = matplotlib.ticker.FuncFormatter(
    lambda x, _: f"{MESES[mdates.num2date(x).month - 1]}-{mdates.num2date(x).strftime('%y')}")
fmt_dia = matplotlib.ticker.FuncFormatter(
    lambda x, _: f"{mdates.num2date(x).day}-{MESES[mdates.num2date(x).month - 1]}")

# Episodios: fecha de anuncio (corta la exposición) y de vigencia
EPIS = {
    "abr24": {"anuncio": "2024-04-11", "vigencia": "2024-04-15"},
    "dic25": {"anuncio": "2025-11-20", "vigencia": "2025-12-01"},
}
