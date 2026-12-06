# Ventanas cortas alrededor de las subas de encaje sobre la vista de FCI MM.
# Outcome: diferencial vista menos plazo fijo nuevo (ambos de PSF, serie 1196 - 1191),
# en el agregado BCRA y en la tasa revelada por fondo (02). El PF nuevo reprecia el
# mismo día que la vista, así que el diferencial limpia buena parte de los cambios
# de política monetaria; no los limpia si la vista y el PF tienen distinto traslado.
import pathlib
import numpy as np
import pandas as pd

RAIZ = pathlib.Path(__file__).resolve().parents[3]
OUT = RAIZ / "Code/output/tasa_vista"

t = pd.read_csv(RAIZ / "Data/raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
t["spread"] = t.vista_rem_psf - t.pf_psf
f = pd.read_parquet(OUT / "tasa_vista_fondo_dia.parquet")
f["spread_c"] = f.rv_c - f.pf_psf
f["spread_a"] = f.rv_a - f.pf_psf

EVENTOS = {
    "2024-04-15": ("0 a 10%", "sin cambio de TPM ese día"),
    "2024-05-15": ("10 a 15%", "TPM 50 a 40 el 14-may"),
    "2024-11-01": ("15 a 20%", "TPM 40 a 35 el mismo día"),
    "2025-08-01": ("20 a 30%", "sin TPM; fin de LEFI el 10-jul"),
    "2025-08-15": ("30 a 40%", "sin TPM"),
}
K = 5  # días hábiles a cada lado

def delta(serie, e, k=K):
    s = serie.dropna()
    pre = s[s.index < e].tail(k)
    post = s[s.index >= e].head(k)
    return post.mean() - pre.mean()

filas = []
fondo_ev = []
for e, (paso, nota) in EVENTOS.items():
    e = pd.Timestamp(e)
    fila = {"evento": e.date(), "paso": paso, "nota": nota}
    for c in ["vista_rem_psf", "pf_psf", "spread", "pases_terceros_1d", "badlar_priv"]:
        fila[c] = delta(t[c], e)
    # fondo por fondo, mismas ventanas
    g = []
    for cod, x in f.groupby("cod_cnv"):
        x = x.set_index("fecha_dev")
        if (x.index < e).sum() >= 3 and (x.index >= e).sum() >= 3:
            g.append({"cod_cnv": cod, "fondo": x.fondo.iloc[0], "evento": e.date(),
                      "d_rv_c": delta(x.rv_c, e), "d_spread_c": delta(x.spread_c, e),
                      "d_spread_a": delta(x.spread_a, e), "wv": x.wv[x.index < e].tail(K).mean()})
    g = pd.DataFrame(g)
    fondo_ev.append(g)
    fila["n_fondos"] = len(g)
    fila["fondos_d_spread_med"] = g.d_spread_c.median() if len(g) else np.nan
    fila["fondos_d_spread_p25"] = g.d_spread_c.quantile(.25) if len(g) else np.nan
    fila["fondos_d_spread_p75"] = g.d_spread_c.quantile(.75) if len(g) else np.nan
    # placebo: distribución del cambio del diferencial agregado en fechas sin evento
    filas.append(fila)

r = pd.DataFrame(filas)

# placebo para el agregado: todas las fechas de 2024-2025 a más de 15 días hábiles de un evento
# o de un cambio de TPM
idx = t.loc["2024-02-01":"2025-09-30"].index
tpm_cambio = t.tpm.diff().fillna(0).ne(0)
marcas = list(map(pd.Timestamp, EVENTOS)) + list(t.index[tpm_cambio])
pos = {d: i for i, d in enumerate(t.index)}
lejos = [d for d in idx if all(abs(pos[d] - pos.get(m, -999)) > 15 for m in marcas if m in pos)]
plac = pd.Series([delta(t.spread, d) for d in lejos], index=lejos)
r["placebo_p05"] = plac.quantile(.05)
r["placebo_p95"] = plac.quantile(.95)
r["placebo_sd"] = plac.std()
r.to_csv(OUT / "eventos_diferencial.csv", index=False)
pd.concat(fondo_ev).to_csv(OUT / "eventos_por_fondo.csv", index=False)
pd.set_option("display.width", 250)
print(r.round(2).to_string())
print("placebo n =", len(plac))
