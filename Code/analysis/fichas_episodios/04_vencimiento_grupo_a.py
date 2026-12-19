# Fichas de episodios (dic-2026). Lee de Data/ del repo; las salidas quedan en Code/output/fichas_episodios.
import os; from pathlib import Path; R=str(Path(__file__).resolve().parents[3])+'/'; os.makedirs(R+'Code/output/fichas_episodios', exist_ok=True); os.chdir(R+'Code/output/fichas_episodios')
import pandas as pd, numpy as np
p=pd.read_parquet(R+'Data/processed/FondosCNV/panel_fondo_dia.parquet')
cw=pd.read_csv(R+'Data/crosswalks/fondos_cnv_lfc.csv')[['cod_cnv','lfc']]
a=pd.read_parquet(R+'Data/processed/FondosCNV/carteras_ancha.parquet')
a=a[(a.clasificacion_cnv=='Plazo Fijo')&(a.cartera_valida==1)]
cut='2026-03-20'
x=a[(a.cartera_al<cut)&(a.cartera_al>='2026-02-01')].sort_values('cartera_al').groupby('lfc').tail(4)
v=x.groupby('lfc')[['pct_disponibilidades','pct_titulos']].mean().fillna(0)
g=pd.read_csv('grupoA_2026-03-20.csv',index_col=0); g.index=g.index.astype(str)
e=v.join(g.shA,how='inner').reset_index(); e['lfc']=e.lfc.astype(int)
e['vA']=e.pct_disponibilidades*e.shA/100
cw['lfc']=pd.to_numeric(cw.lfc,errors='coerce')
p=p[(p.fecha>='2026-01-15')&(p.fecha<='2026-05-15')].merge(cw,on='cod_cnv').merge(e,on='lfc')
p=p[p.pct_titulos<3].sort_values(['lfc','fecha']); p['d']=p.groupby('lfc').tna_bruta.diff()
dates=sorted(p.fecha.unique()); prev={dates[i]:dates[i-1] for i in range(1,len(dates))}
p['dev']=p.fecha.map(prev); p=p.dropna(subset=['d','dev']); p=p[p.d.abs()<15]
res=[]
for dv,gg in p.groupby('dev'):
    if len(gg)<20: continue
    for nm,col in [('vista','pct_disponibilidades'),('vistaA','vA')]:
        X=np.c_[np.ones(len(gg)),gg[col]/100]; y=gg.d.values
        b=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@b; XtX=np.linalg.inv(X.T@X); V=XtX@(X.T*(r**2))@X@XtX
        res.append((pd.Timestamp(dv).date(),nm,len(gg),b[1],np.sqrt(V[1,1]),gg.d.mean()))
r=pd.DataFrame(res,columns=['dev','x','n','beta','se','dmedio'])
print(r[r.dev.astype(str).between('2026-03-27','2026-04-06')].round(2).to_string())
q=r[(r.x=='vistaA')&~r.dev.astype(str).between('2026-03-30','2026-04-02')]
print('placebo vistaA sd',round(q.beta.std(),2), q.beta.quantile([.05,.95]).round(2).tolist(), 'n dias',len(q))
print(r[(r.x=='vista')&(r.dev.astype(str).str[8:10].isin(['27','28','29','30','31','01','02']))].round(2).to_string())
