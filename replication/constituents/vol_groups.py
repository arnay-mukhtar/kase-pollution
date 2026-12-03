import numpy as np, pandas as pd
R='raw/'
def vol(v):
    v=str(v).strip()
    if v in ('nan','','-'): return np.nan
    m={'K':1e3,'M':1e6,'B':1e9}
    return float(v[:-1].replace(',',''))*m[v[-1]] if v[-1] in m else float(v.replace(',',''))
kas={'KZAP':'kzap_share.csv','HSBK':'hsbk_share.csv','KEGC':'kegc_share.csv','KZTO':'kzto_share.csv',
     'KCEL':'kcel_share.csv','KZTK':'kztk_share.csv','CCBN':'ccbn_share.csv','KMGZ':'kmgz_share.csv',
     'KSPI':'kspi_share.csv','AIRA':'aira_share.csv'}
V={}
for k,f in kas.items():
    d=pd.read_csv(R+f,thousands=','); d['Date']=pd.to_datetime(d.Date,format='%m/%d/%Y')
    d=d.drop_duplicates('Date').set_index('Date').sort_index(); v=d['Vol.'].map(vol); V[k]=np.log(v.where(v>0))
V=pd.DataFrame(V).sort_index()
Z=(V-V.mean())/V.std()
F=pd.DataFrame(False,index=Z.index,columns=Z.columns); F['KZAP']=True; F['HSBK']=True; F['KSPI']=True; F['AIRA']=True
F.loc[Z.index<'2021-06-14','KCEL']=True
G=pd.DataFrame({'vD':Z.where(~F).mean(1),'vF':Z.where(F).mean(1)}); G['vDF']=G.vD-G.vF
for g in ['vD','vF','vDF']:
    for j in range(1,6): G[f'{g}_l{j}']=G[g].shift(j)
P=pd.read_csv('stock_panel2.csv',parse_dates=['date'])
P=P.drop(columns=[c for c in P.columns if c.startswith(('vD','vF'))])
G.index.name='date'
P=P.merge(G.reset_index(),on='date',how='left'); P.to_csv('stock_panel2.csv',index=False)
print('vol groups ok',P.vD.notna().sum())
