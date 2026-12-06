# Baja series diarias de tasas del BCRA (API v4) que se usan como insumo o control.
# Salida: Data/raw/bcra_tasas/bcra_tasas_diarias.csv (fecha x serie, TNA en %).
import json, subprocess, pathlib
import pandas as pd

RAIZ = pathlib.Path(__file__).resolve().parents[3]
OUT = RAIZ / "Data/raw/bcra_tasas"
OUT.mkdir(parents=True, exist_ok=True)

SERIES = {
    7: "badlar_priv",
    11: "baibar",
    12: "pf30_total",
    150: "pases_terceros_1d",
    160: "tpm",
    1189: "pf_pesos",
    1190: "pf_personas",
    1191: "pf_psf",          # plazo fijo de prestadores de servicios financieros
    1192: "pf_otras_pj",
    1196: "vista_rem_psf",   # vista remunerada de prestadores de servicios financieros
}

def baja(v, desde="2023-06-01", hasta="2026-11-30"):
    url = (f"https://api.bcra.gob.ar/estadisticas/v4.0/monetarias/{v}"
           f"?desde={desde}&hasta={hasta}&limit=3000")
    raw = subprocess.run(["curl", "-s", "--max-time", "60", url],
                         capture_output=True, text=True).stdout
    r = json.loads(raw)["results"]
    if r and "detalle" in r[0]:
        r = r[0]["detalle"]
    d = pd.DataFrame(r)
    d["serie"] = SERIES[v]
    return d

d = pd.concat([baja(v) for v in SERIES])
d["fecha"] = pd.to_datetime(d["fecha"])
p = d.pivot_table(index="fecha", columns="serie", values="valor").sort_index()
p.to_csv(OUT / "bcra_tasas_diarias.csv")
print(p.shape, p.index.min(), p.index.max())
