# Escalera de especificaciones para el 15-4-2024 (A 7988), panel fondo x semana.
#   0. DiD 2x2: alto x post, sin efectos fijos.
#   1. Efectos fijos de fondo y de semana.
#   2. Exposición continua v (proporción previa en vista, 0 a 1).
#   3. Estudio de evento semanal ene-jul 2024, con la exposición post 18-3 y la previa al 12-3.
#   4. Respuesta habitual a la TPM: v x dTPM con dos rezagos, ventana 22-3 a 20-12-2024.
#   5. Placebos: fechas sin encaje ni TPM y exposición a caución en lugar de vista.
#   6. Robustez: ponderado por patrimonio, sin fondos con títulos, exposición previa al 12-3,
#      sin los fondos chicos, ventana larga.
#   7. Los otros escalones (may-24, nov-24, ago-25) con su propia exposición.
# Ventana corta del 15-4: pre = semanas al 22-3, 29-3 y 5-4 (después del fin de los pases
# del 18-3); se saca la semana del anuncio (12-4); post = 19-4 a 10-5 (antes de la A 8000).
# Errores agrupados por fondo en todo.
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import matplotlib
import matplotlib.dates as mdates
from comun import FD, CNV, OUT, MESES

Y = {"y_neto": "Rendimiento neto (TNA, %)", "fee_medio": "Honorarios (% anual)",
     "flujo_pn": "Flujo neto / patrimonio (%, semanal)", "pct_disponibilidades": "Vista (% del PN)",
     "pct_plazo_fijo": "Plazo fijo (% del PN)", "pct_caucion": "Caución (% del PN)"}
COMP = ["pct_disponibilidades", "pct_plazo_fijo", "pct_caucion", "pct_titulos"]

# --- carteras válidas (misma limpieza que 07) -----------------------------------------
lin = pd.read_parquet(CNV / "carteras_lineas.parquet")
mal = lin.loc[(lin.pct > 100.5) | (lin.cartera_al.dt.year < 2019), ["lfc", "cartera_al"]].drop_duplicates()
mal = set(zip(mal.lfc.astype(str), mal.cartera_al.astype("datetime64[ns]")))
def valida(df):
    k = [x in mal for x in zip(df.lfc.astype(str), df.cartera_al.astype("datetime64[ns]"))]
    return (df.cartera_valida == 1).values & ~np.array(k)

a = pd.read_parquet(CNV / "carteras_ancha.parquet")
a = a[(a.clasificacion_cnv == "Plazo Fijo")].drop_duplicates(["lfc", "cartera_al"])
a = a[valida(a)].copy()
a["lfc"] = a.lfc.astype(str)
a[COMP] = a[COMP].fillna(0)

def exposicion(corte=None, desde=None, hasta=None):
    if desde is not None:
        x = a[(a.cartera_al >= desde) & (a.cartera_al <= hasta)]
    else:
        c = pd.Timestamp(corte)
        x = a[(a.cartera_al < c) & (a.cartera_al >= c - pd.Timedelta(days=45))]
        x = x.sort_values("cartera_al").groupby("lfc").tail(4)
    g = x.groupby("lfc").agg(v=("pct_disponibilidades", "mean"), cauc=("pct_caucion", "mean"),
                             pf=("pct_plazo_fijo", "mean"), tit=("pct_titulos", "mean"),
                             pn_pre=("pn_cartera", "mean"), n=("cartera_al", "size"))
    g = g[g.n >= 2]
    g[["v", "cauc", "pf"]] /= 100
    g["alto"] = (g.v > g.v.median()).astype(int)
    return g

# --- panel semanal ---------------------------------------------------------------------
s = pd.read_parquet(CNV / "panel_fondo_semana.parquet").sort_values(["cod_cnv", "semana"])
s = s[s.lfc.notna()].copy()
s["lfc"] = s.lfc.astype(str)
s["y_neto"] = s.tna_bruta - s.fee_medio
s["flujo_pn"] = 100 * s.flujo / s.groupby("cod_cnv").pn.shift(1)
ok = s.cartera_al.notna().to_numpy().copy()
ok[ok] = valida(s[ok])
s.loc[~ok, COMP] = np.nan
s.loc[ok, COMP] = s.loc[ok, COMP].fillna(0)

t = pd.read_csv(FD / "raw/bcra_tasas/bcra_tasas_diarias.csv", parse_dates=["fecha"]).set_index("fecha")
dia = pd.date_range("2023-06-01", "2026-11-30")
tpm = t.tpm.reindex(dia).ffill().shift(1)          # tasa del día de devengamiento
tpm[tpm.index > "2025-07-10"] = np.nan
tw = tpm.groupby(tpm.index.to_period("W-FRI").end_time.normalize()).mean()
s["tpm_w"] = s.semana.map(tw)
dtw = tw.diff()
for k in range(3):
    s[f"dtpm{k}"] = s.semana.map(dtw.shift(k))

def armar(e, semanas):
    x = s[s.semana.isin(semanas)].merge(e, left_on="lfc", right_index=True)
    lo, hi = x.flujo_pn.quantile([.01, .99])
    x["flujo_pn"] = x.flujo_pn.clip(lo, hi)
    return x

def est(x, y, rhs, fe=True, w=None, devolver=False):
    z = x.dropna(subset=[y] + [r for r in rhs.replace(":", " + ").split(" + ") if r in x])
    f = f"{y} ~ {rhs}" + (" + C(lfc) + C(semana)" if fe else "")
    m = (smf.wls(f, z, weights=z[w]) if w else smf.ols(f, z)).fit(
        cov_type="cluster", cov_kwds={"groups": z.lfc.astype("category").cat.codes})
    return m if devolver else m

def fila(m, c, paso, y, extra=""):
    return {"paso": paso, "outcome": y, "coef": c, "b": m.params[c], "ee": m.bse[c], "p": m.pvalues[c],
            "N": int(m.nobs), "fondos": int(m.model.data.frame.lfc.nunique()), "nota": extra}

V = pd.Timestamp("2024-04-15")
PRE = pd.to_datetime(["2024-03-22", "2024-03-29", "2024-04-05"])
POST = pd.to_datetime(["2024-04-19", "2024-04-26", "2024-05-03", "2024-05-10"])
E = exposicion(desde="2024-03-22", hasta="2024-04-05")      # post fin de pases
E0 = exposicion(corte="2024-03-12")                         # antes del 12-3
x = armar(E, PRE.append(POST))
x["post"] = x.semana.isin(POST).astype(int)
x["vpost"] = x.v * x.post
x["alto_post"] = x.alto * x.post
print(f"ventana corta: {x.lfc.nunique()} fondos; vista p25/p50/p75 {E.v.quantile([.25,.5,.75]).round(2).tolist()}; "
      f"corr(v post 18-3, v pre 12-3) = {E.v.corr(E0.v):.2f}")

R = []
for y in Y:
    R.append(fila(est(x, y, "alto + post + alto:post", fe=False), "alto:post", "0 DiD 2x2", y))
    R.append(fila(est(x, y, "alto_post"), "alto_post", "1 EF fondo y semana", y))
    R.append(fila(est(x, y, "vpost"), "vpost", "2 exposición continua", y))

# --- 3. estudio de evento semanal ene-jul 2024 ------------------------------------------
SEM = pd.date_range("2024-01-05", "2024-07-26", freq="W-FRI")
REF = pd.Timestamp("2024-04-05")
def evento(e, y):
    z = armar(e, SEM)
    cols = []
    for i, w in enumerate(SEM):
        if w != REF:
            z[f"k{i}"] = z.v * (z.semana == w)
            cols.append(f"k{i}")
    m = est(z, y, " + ".join(cols))
    out = pd.DataFrame({"semana": [w for w in SEM if w != REF],
                        "b": [m.params[c] for c in cols], "ee": [m.bse[c] for c in cols]})
    # pretendencias: semanas desde el 22-3 (post pases) y semanas ene a 8-3
    def wald(ws):
        cc = [c for c, w in zip(cols, out.semana) if w in ws]
        return m.f_test(" = 0, ".join(cc) + " = 0").pvalue if cc else np.nan
    p1 = wald(set(PRE[:2]))
    p2 = wald(set(SEM[SEM <= "2024-03-08"]))
    return pd.concat([out, pd.DataFrame({"semana": [REF], "b": [0.0], "ee": [0.0]})]).sort_values("semana"), p1, p2

ES = {}
for nom, e in [("post18mar", E), ("pre12mar", E0)]:
    for y in Y:
        es, p1, p2 = evento(e, y)
        ES[(nom, y)] = es
        es.assign(exposicion=nom, outcome=y).to_csv(OUT / f"escalera_es_{nom}_{y}.csv", index=False)
        post = es[es.semana.isin(POST)]
        R.append({"paso": f"3 estudio de evento ({'exp. 22-3 a 5-4' if nom == 'post18mar' else 'exp. antes del 12-3'})",
                  "outcome": y, "coef": "promedio b post 19-4 a 10-5", "b": post.b.mean(), "ee": np.nan,
                  "p": np.nan, "N": np.nan, "fondos": len(e),
                  "nota": f"pretendencia 22-3 y 29-3: p={p1:.3f}; ene a 8-3: p={p2:.3f}"})

# --- 4. respuesta habitual a la TPM ----------------------------------------------------
SEM4 = pd.date_range("2024-03-22", "2024-12-20", freq="W-FRI")
z = armar(E, SEM4)
z["p_abr"] = z.v * z.semana.isin(POST)
z["p_may"] = z.v * ((z.semana >= "2024-05-17") & (z.semana <= "2024-10-25"))
z["p_nov"] = z.v * (z.semana >= "2024-11-08")
for k in range(3):
    z[f"vd{k}"] = z.v * z[f"dtpm{k}"]
z = z[z.semana != "2024-04-12"]
for y in Y:
    m = est(z, y, "p_abr + p_may + p_nov + vd0 + vd1 + vd2")
    bt = m.params[["vd0", "vd1", "vd2"]].sum()
    R.append(fila(m, "p_abr", "4 + v x dTPM (semanal, mar-dic)", y, f"suma b TPM = {bt:.3f}"))
coef02 = pd.read_csv(OUT / "modelo_abr24_coef.csv")
c = coef02[coef02.outcome == "dy_neto"].set_index("coef").est
R.append({"paso": "4 + v x dTPM (diario, modelo 02)", "outcome": "y_neto", "coef": "g(t)+g(t+1) 15-4",
          "b": c["e15abr"] + c["e15abr_1"], "ee": np.nan, "p": np.nan, "N": np.nan, "fondos": np.nan,
          "nota": "primeras diferencias diarias; ee agrupado 1,6 y p de aleatorización 0,007 (ver 02)"})

# --- 5. placebos -----------------------------------------------------------------------
CAMBIOS = pd.to_datetime(["2024-03-12", "2024-03-18", "2024-04-11", "2024-04-15", "2024-04-25", "2024-05-02",
                          "2024-05-14", "2024-05-15", "2024-07-22", "2024-10-17", "2024-10-18", "2024-11-01",
                          "2024-12-06", "2025-01-31", "2025-06-10", "2025-07-10", "2025-07-17", "2025-07-25",
                          "2025-08-01", "2025-08-18", "2025-09-01", "2025-11-01", "2025-11-20", "2025-12-01",
                          "2026-01-01", "2026-04-01"])
cand = pd.date_range("2024-06-07", "2026-08-28", freq="W-FRI")
cand = [c for c in cand if not any((CAMBIOS >= c - pd.Timedelta(days=39)) & (CAMBIOS <= c + pd.Timedelta(days=24)))]
pl = []
for c in cand:
    pre = pd.DatetimeIndex([c - pd.Timedelta(weeks=k) for k in (4, 3, 2)])
    post = pd.DatetimeIndex([c + pd.Timedelta(weeks=k) for k in range(4)])
    e = exposicion(corte=c - pd.Timedelta(days=10))
    zz = armar(e, pre.append(post))
    zz["vpost"] = zz.v * zz.semana.isin(post)
    for y in Y:
        try:
            m = est(zz, y, "vpost")
            pl.append({"fecha": c, "outcome": y, "b": m.params["vpost"]})
        except Exception:
            pass
pl = pd.DataFrame(pl)
pl.to_csv(OUT / "escalera_placebos.csv", index=False)
obs = {r["outcome"]: r["b"] for r in R if r["paso"] == "2 exposición continua"}
for y in Y:
    q = pl[pl.outcome == y].b
    R.append({"paso": "5 placebo de fecha", "outcome": y, "coef": "vpost en fechas sin cambios",
              "b": q.mean(), "ee": q.std(), "p": np.mean(np.abs(q) >= abs(obs[y])), "N": len(q),
              "fondos": np.nan, "nota": "b = media y ee = desvío de los placebos; p = share con |b| >= observado"})
x["cpost"] = x.cauc * x.post
for y in Y:
    R.append(fila(est(x, y, "cpost"), "cpost", "5 placebo: exposición a caución", y))
    m = est(x, y, "vpost + cpost")
    R.append(fila(m, "vpost", "5 vista y caución juntas", y, f"caución: {m.params['cpost']:.2f} ({m.bse['cpost']:.2f})"))

# --- 6. robustez sobre el paso 2 -------------------------------------------------------
for y in Y:
    R.append(fila(est(x, y, "vpost", w="pn_pre"), "vpost", "6 ponderado por patrimonio", y))
    R.append(fila(est(x[x.tit < 3], y, "vpost"), "vpost", "6 sin fondos con títulos", y))
    R.append(fila(est(x[x.pn_pre > x.pn_pre.quantile(.25)], y, "vpost"), "vpost", "6 sin el cuartil más chico", y))
    x0 = armar(E0, PRE.append(POST))
    x0["vpost"] = x0.v * x0.semana.isin(POST)
    R.append(fila(est(x0, y, "vpost"), "vpost", "6 exposición antes del 12-3", y))
    xl = armar(E, SEM[(SEM != "2024-04-12")])
    xl["vpost"] = xl.v * (xl.semana >= "2024-04-19")
    R.append(fila(est(xl, y, "vpost"), "vpost", "6 ventana larga ene-jul", y))

# --- 7. otros escalones --------------------------------------------------------------
OTROS = {"may24": ("2024-05-02", "2024-05-15", "2024-04-15", 5, 40.0),
         "nov24": ("2024-10-17", "2024-11-01", "2024-05-15", 5, 35.0),
         "ago25": ("2025-07-17", "2025-08-01", "2024-11-01", 20, None)}
R.append({**{k: v for k, v in R[2].items()}, "paso": "7 abr24 (referencia)", "nota": "dAlícuota 10 p.p.; costo 7,0 p.p."})
for ev, (an, vg, prev, dal, tasa) in OTROS.items():
    an, vg, prev = map(pd.Timestamp, (an, vg, prev))
    if tasa is None:
        tasa = t.pases_terceros_1d.loc[vg - pd.Timedelta(days=7): vg - pd.Timedelta(days=1)].mean()
    fr = pd.date_range(an - pd.Timedelta(days=27), vg + pd.Timedelta(days=30), freq="W-FRI")
    pre = fr[(fr < an) & (fr > prev + pd.Timedelta(days=4))][-3:]
    p0 = fr[fr >= vg + pd.Timedelta(days=2)][0]
    post = pd.DatetimeIndex([p0 + pd.Timedelta(weeks=k) for k in range(4)])
    e = exposicion(corte=an)
    zz = armar(e, pre.append(post))
    zz["vpost"] = zz.v * zz.semana.isin(post)
    costo = dal * tasa / 100
    for y in Y:
        R.append(fila(est(zz, y, "vpost"), "vpost", f"7 {ev}", y,
                      f"dAlícuota {dal} p.p.; costo {costo:.1f} p.p.; pre {', '.join(f'{d:%d-%m}' for d in pre)}"))

T = pd.DataFrame(R)
T.to_csv(OUT / "escalera_abr24.csv", index=False)

# tabla compacta: paso x outcome, "b (ee)"
def celda(r):
    if pd.isna(r.ee):
        return f"{r.b:.2f}"
    return f"{r.b:.2f} ({r.ee:.2f})" + ("*" if r.p < .05 else "") if not pd.isna(r.p) else f"{r.b:.2f} ({r.ee:.2f})"
T["celda"] = T.apply(celda, axis=1)
C = T.pivot_table(index="paso", columns="outcome", values="celda", aggfunc="first", sort=False)[list(Y)]
C.to_csv(OUT / "escalera_abr24_compacta.csv")
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 30)
print(C.to_string())
print(T[T.nota != ""][["paso", "outcome", "nota"]].to_string())

# --- figuras ---------------------------------------------------------------------------
MARCAS = [("2024-03-12", "0.7", ":"), ("2024-03-18", "0.7", ":"), ("2024-04-11", "0.7", ":"),
          ("2024-04-15", "0.3", (0, (4, 2))), ("2024-04-25", "0.7", ":"), ("2024-05-14", "0.7", ":"),
          ("2024-05-15", "0.3", (0, (4, 2)))]
def ejes(ax):
    for f, col, ls in MARCAS:
        ax.axvline(pd.Timestamp(f), color=col, lw=0.6, ls=ls)
    ax.axhline(0, color="0.5", lw=0.5)
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: MESES[mdates.num2date(v).month - 1]))

fig, axs = plt.subplots(3, 2, figsize=(6.4, 6.6), sharex=True)
for ax, (y, tit), let in zip(axs.flat, Y.items(), "abcdef"):
    es = ES[("post18mar", y)]
    ax.fill_between(es.semana, es.b - 1.96 * es.ee, es.b + 1.96 * es.ee, color="0.85", lw=0)
    ax.plot(es.semana, es.b, color="black", lw=1.0, marker="o", ms=2)
    ejes(ax)
    ax.set_title(f"({let}) {tit}", loc="left")
fig.tight_layout()
fig.savefig(OUT / "fig_escalera_es_abr24.pdf"); fig.savefig(OUT / "fig_escalera_es_abr24.png")

fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.6), sharex=True)
for ax, y, let in zip(axs, ["y_neto", "pct_disponibilidades"], "ab"):
    for nom, col, ls, lab in [("post18mar", "black", "-", "Exposición 22-3 a 5-4"),
                              ("pre12mar", "0.5", (0, (4, 1.5)), "Exposición antes del 12-3")]:
        es = ES[(nom, y)]
        ax.plot(es.semana, es.b, color=col, ls=ls, lw=1.0, label=lab)
    ejes(ax)
    ax.set_title(f"({let}) {Y[y]}", loc="left")
h, l = axs[0].get_legend_handles_labels()
fig.tight_layout(rect=(0, 0.08, 1, 1))
fig.legend(h, l, loc="lower center", ncol=2, fontsize=7.5)
fig.savefig(OUT / "fig_escalera_es_exposiciones.pdf"); fig.savefig(OUT / "fig_escalera_es_exposiciones.png")
print("placebos:", len(cand), "fechas")

# --- 3b. versión diaria del rendimiento, en niveles -------------------------------------
# Para cada día, pendiente del rendimiento neto (menos su mediana del 25-3 al 11-4) sobre v.
# MCO y regresión de mediana: el promedio semanal arrastra días atípicos de pocos fondos.
from comun import RAIZ
dd = pd.read_parquet(CNV / "panel_fondo_dia.parquet")
cw = pd.read_csv(RAIZ / "Data/crosswalks/fondos_cnv_lfc.csv")
cw = cw[cw.revisado == 1][["cod_cnv", "lfc"]].astype({"lfc": str})
dd = dd.merge(cw, on="cod_cnv").merge(E[["v"]], left_on="lfc", right_index=True)
dd["y"] = dd.tna_bruta - dd.fee_medio
dd = dd[(dd.fecha >= "2024-03-20") & (dd.fecha <= "2024-06-14")]
base = dd[(dd.fecha >= "2024-03-25") & (dd.fecha <= "2024-04-11")].groupby("lfc").y.median()
dd["yd"] = dd.y - dd.lfc.map(base)
rr = []
for f, g in dd.groupby("fecha"):
    g = g[g.yd.abs() < 40]
    m = smf.ols("yd ~ v", g).fit(cov_type="HC1")
    q = smf.quantreg("yd ~ v", g).fit(q=.5)
    rr.append({"fecha": f, "b_mco": m.params.v, "ee_mco": m.bse.v, "b_mediana": q.params.v,
               "ee_mediana": q.bse.v, "fondos": len(g)})
rr = pd.DataFrame(rr)
rr.to_csv(OUT / "escalera_diaria_niveles_abr24.csv", index=False)
pre_m = rr[(rr.fecha >= "2024-04-08") & (rr.fecha <= "2024-04-11")].b_mediana.mean()
for a_, b_ in [("2024-04-16", "2024-04-25"), ("2024-04-26", "2024-05-14"), ("2024-05-20", "2024-06-14")]:
    print(f"mediana {a_} a {b_}: {rr[(rr.fecha >= a_) & (rr.fecha <= b_)].b_mediana.mean() - pre_m:.2f} "
          "respecto del 8 al 11-4")

fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.fill_between(rr.fecha, rr.b_mediana - 1.96 * rr.ee_mediana, rr.b_mediana + 1.96 * rr.ee_mediana,
                color="0.85", lw=0)
ax.plot(rr.fecha, rr.b_mediana, color="black", lw=1.0, label="Regresión de mediana")
ax.plot(rr.fecha, rr.b_mco, color="0.5", lw=0.9, ls=(0, (4, 1.5)), label="MCO")
for f, col, ls in MARCAS[2:]:
    ax.axvline(pd.Timestamp(f), color=col, lw=0.6, ls=ls)
ax.axhline(0, color="0.5", lw=0.5)
from comun import fmt_dia
ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=0, interval=2))
ax.xaxis.set_major_formatter(fmt_dia)
ax.set_ylabel("p.p. de TNA por unidad de v")
ax.legend(loc="lower left")
fig.tight_layout()
fig.savefig(OUT / "fig_escalera_diaria_abr24.pdf"); fig.savefig(OUT / "fig_escalera_diaria_abr24.png")

# composición neta de la reversión a la media que muestran los placebos
for y in Y:
    q = pl[pl.outcome == y].b
    print(f"{y}: observado {obs[y]:.2f}, media placebo {q.mean():.2f}, diferencia {obs[y] - q.mean():.2f} "
          f"(desvío placebo {q.std():.2f})")
