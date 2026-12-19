# Fichas de episodios (dic-2026). Lee de Data/ del repo; las salidas quedan en Code/output/fichas_episodios.
import os; from pathlib import Path; R=str(Path(__file__).resolve().parents[3])+'/'; os.makedirs(R+'Code/output/fichas_episodios', exist_ok=True); os.chdir(R+'Code/output/fichas_episodios')
import pandas as pd, numpy as np
p=pd.read_parquet(R+'Data/processed/FondosCNV/panel_fondo_dia.parquet')
cw=pd.read_csv(R+'Data/crosswalks/fondos_cnv_lfc.csv')[['cod_cnv','lfc']]
e=pd.read_csv('exp_abr2024.csv')[['lfc','vista','cauc','pf','tit','pn']]
p=p[(p.fecha>='2024-02-01')&(p.fecha<='2024-07-31')].merge(cw,on='cod_cnv').merge(e,on='lfc')
p=p[p.tit<3]
p=p.sort_values(['lfc','fecha']); p['d']=p.groupby('lfc').tna_bruta.diff()
# fecha de devengamiento = dia habil previo al VCP
dates=sorted(p.fecha.unique()); prev={dates[i]:dates[i-1] for i in range(1,len(dates))}
p['dev']=p.fecha.map(prev)
p=p.dropna(subset=['d','dev'])
# recorte de outliers de un dia
p=p[p.d.abs()<15]
res=[]
for dv,g in p.groupby('dev'):
    if len(g)<20: continue
    X=np.c_[np.ones(len(g)),g.vista/100]; y=g.d.values
    b,_,_,_=np.linalg.lstsq(X,y,rcond=None); r=y-X@b
    V=np.linalg.inv(X.T@X)@(X.T*(r**2))@X@np.linalg.inv(X.T@X)
    res.append((pd.Timestamp(dv).date(),len(g),b[1],np.sqrt(V[1,1]),g.d.mean()))
r=pd.DataFrame(res,columns=['dev','n','beta','se','dmedio'])
r.to_csv('beta_diaria_2024.csv',index=False)
ev=r[r.dev.astype(str).isin(['2024-03-11','2024-03-12','2024-03-18','2024-04-11','2024-04-12','2024-04-15','2024-04-16','2024-04-25','2024-05-14','2024-05-15'])]
print(ev.round(2).to_string())
q=r[~r.dev.astype(str).isin(ev.dev.astype(str))]
print('resto de dias: n',len(q),'sd beta',round(q.beta.std(),2),'p5 p95',q.beta.quantile([.05,.95]).round(2).tolist())
print('fondos n en 15-abr', r[r.dev.astype(str)=='2024-04-15'].n.values)
