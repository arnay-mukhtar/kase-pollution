import numpy as np, pandas as pd
R='raw/'
def load(f):
    d=pd.read_csv(R+f,thousands=','); d['Date']=pd.to_datetime(d.Date,format='%m/%d/%Y')
    d=d.sort_values('Date').drop_duplicates('Date')
    d['ret']=100*np.log(d.Price/d.Price.shift())
    gap=(d.Date-d.Date.shift()).dt.days
    d.loc[gap>7,'ret']=np.nan
    return d.set_index('Date')['ret']
files={'KZAP':'kzap_share.csv','HSBK':'hsbk_share.csv','KEGC':'kegc_share.csv','KZTO':'kzto_share.csv',
 'KCEL':'kcel_share.csv','KZTK':'kztk_share.csv','CCBN':'ccbn_share.csv','KMGZ':'kmgz_share.csv',
 'KAPq':'kzap_drc_A.csv','HSBKq':'hsbk_drc_A.csv','KZAPd':'kzap_drc_B.csv','HSBKd':'hsbk_drc_B.csv',
 'KZTKp':'kztk_pref.csv','KSPI':'kspi_share.csv','AIRA':'aira_share.csv','USDKZT':'usdkzt.csv'}
S=pd.DataFrame({k:load(v) for k,v in files.items()})
P=pd.read_csv('../panel_cds.csv',parse_dates=['date']).set_index('date')
P=P.join(S,how='left')
# T2 groups
kas=['KZAP','HSBK','KEGC','KZTO','KCEL','KZTK','CCBN','KMGZ','KSPI','AIRA']
F=pd.DataFrame(False,index=P.index,columns=kas)
F['KZAP']=True; F['HSBK']=True; F['KSPI']=True; F['AIRA']=True; F.loc[P.index<'2021-06-14','KCEL']=True
R_=P[kas]
P['rF']=R_.where(F).mean(axis=1); P['rD']=R_.where(~F).mean(axis=1)
P['nF']=R_.where(F).notna().sum(1); P['nD']=R_.where(~F).notna().sum(1)
P['T2']=P.rD-P.rF
# T3
P['d_KZAP']=P.KZAP-(P.KAPq+P.USDKZT); P['d_HSBK']=P.HSBK-(P.HSBKq+P.USDKZT)
P['T3']=P[['d_KZAP','d_HSBK']].mean(axis=1)
P['d_KZAPusd']=P.KZAPd-P.KAPq; P['d_HSBKusd']=P.HSBKd-P.HSBKq
P['eqw_all']=R_.mean(axis=1)
P.reset_index().to_csv('stock_panel.csv',index=False)
print(P[kas+['KAPq','HSBKq','USDKZT','T2','T3']].notna().sum().to_string())
print('nD/nF mean',P.nD.mean().round(2),P.nF.mean().round(2))
print('corr eqw vs index logret',round(P[['eqw_all','logret']].corr().iloc[0,1],3))
print(P[kas+['logret','T2','T3']].std().round(3).to_string())
