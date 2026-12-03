import numpy as np, pandas as pd
R='raw/'
def vol(v):
    v=str(v).strip()
    if v in ('nan','','-'): return np.nan
    m={'K':1e3,'M':1e6,'B':1e9}
    return float(v[:-1].replace(',',''))*m[v[-1]] if v[-1] in m else float(v.replace(',',''))
def load(f):
    d=pd.read_csv(R+f,thousands=','); d['Date']=pd.to_datetime(d.Date,format='%m/%d/%Y')
    return d.sort_values('Date').drop_duplicates('Date').reset_index(drop=True)
P=pd.read_csv('stock_panel.csv',parse_dates=['date'])
kas={'KZAP':'kzap_share.csv','HSBK':'hsbk_share.csv','KEGC':'kegc_share.csv','KZTO':'kzto_share.csv',
     'KCEL':'kcel_share.csv','KZTK':'kztk_share.csv','CCBN':'ccbn_share.csv','KMGZ':'kmgz_share.csv','KSPI':'kspi_share.csv','AIRA':'aira_share.csv'}
for k,f in kas.items():
    d=load(f); lp=np.log(d.Price); gap=(d.Date-d.Date.shift()).dt.days
    # cumulative return close t-1 -> close t+k on the stock's own trading days
    for h in range(0,6):
        c=100*(lp.shift(-h)-lp.shift(1))
        bad=(gap>7)
        for j in range(1,h+1): bad=bad|((d.Date.shift(-j)-d.Date.shift(-j+1)).dt.days>7)
        c[bad]=np.nan
        P=P.merge(pd.DataFrame({'date':d.Date,f'{k}_c{h}':c}),on='date',how='left')
    v=d['Vol.'].map(vol); lv=np.log(v.where(v>0))
    tmp=pd.DataFrame({'date':d.Date,f'{k}_lv':lv})
    for j in range(1,6): tmp[f'{k}_lv_l{j}']=lv.shift(j)
    P=P.merge(tmp,on='date',how='left')
# index cumulative (from panel's logret only available on panel days; use official index series not local) -> skip
# Brent
b=load('brent.csv'); b['br']=100*np.log(b.Price/b.Price.shift())
b=b[['Date','br']].rename(columns={'Date':'date'})
P=P.merge(b,on='date',how='left')
# next Brent trading day return
b2=b.copy(); b2['date']=b2.date.shift(1); b2=b2.rename(columns={'br':'br_next'}).dropna()
P=P.merge(b2,on='date',how='left')
# London midday proxy
for k,f in [('KAPq','kzap_drc_A.csv'),('HSBKq','hsbk_drc_A.csv')]:
    d=load(f); mid=0.5*(np.log(d.Open)+np.log(d.Price)); gap=(d.Date-d.Date.shift()).dt.days
    r=100*(mid-mid.shift()); r[gap>7]=np.nan
    P=P.merge(pd.DataFrame({'date':d.Date,f'{k}_mid':r}),on='date',how='left')
P['d_KZAP_m']=P.KZAP-(P.KAPq_mid+P.USDKZT); P['d_HSBK_m']=P.HSBK-(P.HSBKq_mid+P.USDKZT)
P['T3m']=P[['d_KZAP_m','d_HSBK_m']].mean(axis=1)
# heating season
md=P.date.dt.month*100+P.date.dt.day
P['heat']=((md>=1015)|(md<=415)).astype(int)
# group volume z-scores
F=pd.DataFrame(False,index=P.index,columns=list(kas)); F['KZAP']=True; F['HSBK']=True; F['KSPI']=True; F['AIRA']=True; F.loc[P.date<'2021-06-14','KCEL']=True
Zv=pd.DataFrame({k:(P[f'{k}_lv']-P[f'{k}_lv'].mean())/P[f'{k}_lv'].std() for k in kas})
P['vD']=Zv.where(~F).mean(axis=1); P['vF']=Zv.where(F).mean(axis=1); P['vDF']=P.vD-P.vF
for g in ['vD','vF','vDF']:
    for j in range(1,6): P[f'{g}_l{j}']=P[g].shift(j)   # panel-day lags
P.to_csv('stock_panel2.csv',index=False)
print(P[['br','br_next','KAPq_mid','T3m','vD','KZTO_c5','KZTO_lv']].notna().sum().to_string())
print('heat days',P.heat.sum())
print('corr KZAP c0 vs KZAP',round(P[['KZAP_c0','KZAP']].corr().iloc[0,1],4))
