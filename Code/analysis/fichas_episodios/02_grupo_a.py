# Fichas de episodios (dic-2026). Lee de Data/ del repo; las salidas quedan en Code/output/fichas_episodios.
import os; from pathlib import Path; R=str(Path(__file__).resolve().parents[3])+'/'; os.makedirs(R+'Code/output/fichas_episodios', exist_ok=True); os.chdir(R+'Code/output/fichas_episodios')
import pandas as pd, numpy as np
D=R+'Data/processed/FondosCNV/'
l=pd.read_parquet(D+'carteras_lineas.parquet'); l=l[l.tipo=='plazo_fijo']
A={'Bco Galicia','Bco Nacion','Bco Provincia','Bco Santander Ri','Bco Patagonia','Bco Supervielle','Bco Cordoba','Bco Hipotecario',
'Nvo Bco Indus','Bco Credicoop','Bco Macro Bansud','Bco Valores','Bco BBVA','ICBC','Bco Comafi','HSBC','Citibank','Nvo Bco Santa Fe',
'Bco Ciudad','Bco Itau','JP Morgan Chase','BNP Paribas'}
l['A']=l.contraparte.isin(A)
def sh(cut,days=45):
    x=l[(l.cartera_al<cut)&(l.cartera_al>=pd.Timestamp(cut)-pd.Timedelta(days=days))]
    last=x.groupby('lfc').cartera_al.transform(lambda s: s.isin(sorted(s.unique())[-4:]))
    x=x[last]
    g=x.groupby(['lfc','cartera_al']).apply(lambda d: pd.Series({'pfA':d.pct[d.A].sum(),'pf':d.pct.sum(),'nb':d.contraparte.nunique()}),include_groups=False).groupby('lfc').mean()
    g['shA']=g.pfA/g.pf*100
    return g
e=pd.read_csv('exp_nov2025.csv',index_col=0); e.index=e.index.astype(str)
for cut in ['2025-08-14','2026-03-20']:
    g=sh(cut); g=g[g.pf>1]
    print(cut,len(g),'fondos'); print(g.shA.describe(percentiles=[.1,.25,.5,.75,.9]).round(1)); print('nb mediana',g.nb.median())
    g.to_csv(f'grupoA_{cut}.csv')
# descomposicion de varianza de exposicion = vista * shA (proxy) usando pre-ago
a=pd.read_parquet(D+'carteras_ancha.parquet'); a=a[(a.clasificacion_cnv=='Plazo Fijo')&(a.cartera_valida==1)]
for cut in ['2025-08-14','2026-03-20']:
    x=a[(a.cartera_al<cut)&(a.cartera_al>=pd.Timestamp(cut)-pd.Timedelta(days=45))].sort_values('cartera_al').groupby('lfc').tail(4)
    v=x.groupby('lfc').pct_disponibilidades.mean().fillna(0)
    g=pd.read_csv(f'grupoA_{cut}.csv',index_col=0); g.index=g.index.astype(str)
    m=g.join(v,how='inner'); m['expA']=m.pct_disponibilidades*m.shA/100
    lv=np.log(m.pct_disponibilidades.clip(lower=1)); ls=np.log(m.shA.clip(lower=1)); le=np.log(m.expA.clip(lower=.1))
    print(cut,'n',len(m),'var log vista',round(lv.var(),3),'var log shA',round(ls.var(),3),'corr expA-vista',round(m[['expA','pct_disponibilidades']].corr().iloc[0,1],3))
