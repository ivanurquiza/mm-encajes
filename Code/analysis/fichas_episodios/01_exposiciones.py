# Fichas de episodios (dic-2026). Lee de Data/ del repo; las salidas quedan en Code/output/fichas_episodios.
import os; from pathlib import Path; R=str(Path(__file__).resolve().parents[3])+'/'; os.makedirs(R+'Code/output/fichas_episodios', exist_ok=True); os.chdir(R+'Code/output/fichas_episodios')
import pandas as pd, numpy as np
D=R+'Data/processed/'
a=pd.read_parquet(D+'FondosCNV/carteras_ancha.parquet')
a=a[(a.clasificacion_cnv=='Plazo Fijo')&(a.cartera_valida==1)].copy()
for c in ['pct_disponibilidades','pct_caucion','pct_plazo_fijo','pct_titulos','pct_cuotapartes_fci','pct_plazo_fijo_uva']:
    a[c]=a[c].fillna(0)
a=a.drop_duplicates(['lfc','cartera_al'])
def pre(df,cut,n=4,maxlag=45):
    x=df[(df.cartera_al<cut)&(df.cartera_al>=pd.Timestamp(cut)-pd.Timedelta(days=maxlag))].sort_values('cartera_al')
    x=x.groupby('lfc').tail(n)
    g=x.groupby('lfc').agg(vista=('pct_disponibilidades','mean'),cauc=('pct_caucion','mean'),pf=('pct_plazo_fijo','mean'),
        tit=('pct_titulos','mean'),pn=('pn_cartera','mean'),n=('cartera_al','size'),fondo=('fondo_cnv','first'),ult=('cartera_al','max'))
    return g
def wq(v,w,q):
    i=np.argsort(v); v=np.asarray(v)[i]; w=np.asarray(w)[i]; c=np.cumsum(w)/w.sum(); return v[np.searchsorted(c,q)]
print('==== Pre A7988: anuncio 11-4-2024')
g=pre(a,'2024-04-11'); g=g[g.n>=2]
print(len(g),'fondos; ultima cartera max',g.ult.max())
print(g.vista.describe(percentiles=[.1,.25,.5,.75,.9]).round(1))
print('ponderado PN: p25 p50 p75', [round(wq(g.vista,g.pn,q),1) for q in (.25,.5,.75)])
print('corr vista-cauc', g[['vista','cauc','pf']].corr().round(2))
g.to_csv('exp_abr2024.csv')
# ventana mas larga: antes de 18-3 (fin pases) para ver cuanto cambia la vista
g0=pre(a,'2024-03-12'); 
m=g.join(g0[['vista']],rsuffix='_feb',how='inner'); print('corr vista pre-abr vs pre-12mar', m[['vista','vista_feb']].corr().iloc[0,1].round(2), 'n',len(m), 'cambio mediano', (m.vista-m.vista_feb).median().round(1))
print('==== Pre A8355 / RG1092: anuncio 20-11-2025')
g=pre(a,'2025-11-20'); g=g[g.n>=2]
g['exc']=(g.cauc-20).clip(lower=0); g['sobre20']=g.cauc>20
print(len(g),'fondos; ultima', g.ult.max())
print(g[['vista','cauc','exc','pf']].describe(percentiles=[.1,.25,.5,.75,.9]).round(1))
print('fondos con cauc>20:',g.sobre20.sum(),' share PN:', round(g.pn[g.sobre20].sum()/g.pn.sum()*100,1))
print('Pearson', g[['vista','cauc','exc','pf']].corr().round(2))
print('Spearman', g[['vista','cauc','exc']].corr('spearman').round(2))
def wcorr(x,y,w):
    mx=np.average(x,weights=w); my=np.average(y,weights=w); return np.average((x-mx)*(y-my),weights=w)/np.sqrt(np.average((x-mx)**2,weights=w)*np.average((y-my)**2,weights=w))
print('corr pond PN vista-exc', round(wcorr(g.vista,g.exc,g.pn),2), 'vista-cauc', round(wcorr(g.vista,g.cauc,g.pn),2))
# R2 de vista sobre exc
import numpy.linalg as la
X=np.c_[np.ones(len(g)),g.exc]; b=la.lstsq(X,g.vista,rcond=None)[0]; r=g.vista-X@b; print('R2 vista~exc', round(1-r.var()/g.vista.var(),3))
# post: primeras carteras dic-2025
post=a[(a.cartera_al>='2025-12-01')&(a.cartera_al<'2025-12-20')].groupby('lfc')[['pct_caucion','pct_disponibilidades','pct_plazo_fijo']].mean()
m=g.join(post,how='inner'); print('post dic n',len(m)); print(m[['cauc','pct_caucion','vista','pct_disponibilidades','pf','pct_plazo_fijo']].median().round(1))
print('fondos con cauc>20.5 en dic', (m.pct_caucion>20.5).sum())
g.to_csv('exp_nov2025.csv')
