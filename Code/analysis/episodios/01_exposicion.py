# Exposición fija previa al anuncio: promedio de las últimas cuatro carteras CNV
# dentro de los 45 días anteriores. Se pega al panel semanal sin tocar la base original.
import numpy as np
import pandas as pd
from comun import CNV, OUT, EPIS

a = pd.read_parquet(CNV / "carteras_ancha.parquet")
a = a[(a.clasificacion_cnv == "Plazo Fijo") & (a.cartera_valida == 1)].drop_duplicates(["lfc", "cartera_al"])
cols = ["pct_disponibilidades", "pct_plazo_fijo", "pct_caucion", "pct_titulos",
        "pct_plazo_fijo_uva", "pct_cuotapartes_fci", "pct_operaciones_plazo"]
a[cols] = a[cols].fillna(0)
# pases colocadores y otros plazos que no son PF ni caución se suman a la caución
a["pct_caucion_amp"] = a.pct_caucion + (a.pct_operaciones_plazo - a.pct_plazo_fijo
                                         - a.pct_plazo_fijo_uva - a.pct_caucion).clip(lower=0)

def exposicion(corte, n=4, ventana=45):
    c = pd.Timestamp(corte)
    x = a[(a.cartera_al < c) & (a.cartera_al >= c - pd.Timedelta(days=ventana))]
    x = x.sort_values("cartera_al").groupby("lfc").tail(n)
    g = x.groupby("lfc").agg(vista=("pct_disponibilidades", "mean"), pf=("pct_plazo_fijo", "mean"),
                             cauc=("pct_caucion_amp", "mean"), tit=("pct_titulos", "mean"),
                             pn_pre=("pn_cartera", "mean"), n_carteras=("cartera_al", "size"),
                             fondo=("fondo_cnv", "first"))
    return g[g.n_carteras >= 2]

tabs = []
for ep, f in EPIS.items():
    g = exposicion(f["anuncio"])
    g["exc_cauc"] = (g.cauc - 20).clip(lower=0)
    g["terc_vista"] = pd.qcut(g.vista.rank(method="first"), 3, labels=[1, 2, 3]).astype(int)
    g["episodio"] = ep
    tabs.append(g.reset_index())
    print(ep, len(g), "fondos; vista p25/p50/p75:", g.vista.quantile([.25, .5, .75]).round(1).tolist())
e = pd.concat(tabs)
e.to_csv(OUT / "exposicion_fija.csv", index=False)

# panel semanal con las exposiciones en columnas propias
p = pd.read_parquet(CNV / "panel_fondo_semana.parquet")
for ep in EPIS:
    w = e[e.episodio == ep].set_index("lfc")[["vista", "pf", "cauc", "exc_cauc", "terc_vista"]]
    w.columns = [f"{c}_{ep}" for c in w.columns]
    p = p.merge(w, left_on="lfc", right_index=True, how="left")
p.to_parquet(OUT / "panel_fondo_semana_exp.parquet")
print("panel semanal:", p.shape, "| con exposición abr24:", p.vista_abr24.notna().groupby(p.lfc).any().sum(),
      "fondos | dic25:", p.vista_dic25.notna().groupby(p.lfc).any().sum())
