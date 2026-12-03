import numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
from scipy import stats
from ivx import iv, rf, INST
P=pd.read_csv('stock_panel2.csv',parse_dates=['date'])
st=['KZAP','HSBK','KEGC','KZTO','KCEL','KZTK','CCBN','KMGZ','KSPI','AIRA']
f=lambda r:f"{r['pd']:+.3f} ({r['sepd']:.3f}) p={r['p']:.3f} bd={r['bound']:.3f} N={r['n']}"
print('== T1 stocks: return | volume')
pr={};pv={}
for s in st:
    r=iv(P,s); v=iv(P,f'{s}_lv',extra=[f'{s}_lv_l{j}' for j in range(1,6)]); pr[s]=r['p']; pv[s]=v['p']
    print(f"{s:<5} R {f(r)} | V {f(v)}")
def holm(p):
    p=pd.Series(p).sort_values(); m=len(p); return {k:min(1,max((m-j)*p.iloc[j] for j in range(i+1))) for i,k in enumerate(p.index)}
print('Holm returns',{k:round(v,3) for k,v in holm(pr).items()}); print('Holm volume',{k:round(v,3) for k,v in holm(pv).items()})
print('== portfolios/contrasts')
for y in ['logret','eqw_all','rD','rF','T2','T3','T3m','d_KZAP','d_HSBK','d_KZAP_m','d_HSBK_m']:
    print(f"{y:<9} {f(iv(P,y))}  sdY={iv(P,y)['sdY']:.3f}")
for g in ['vD','vF','vDF']:
    print(f"{g:<9} {f(iv(P,g,extra=[f'{g}_l{j}' for j in range(1,6)]))}")
print('== KZTO diagnostics')
for h in range(6): print('k',h,f(iv(P,f'KZTO_c{h}')))
for s in ['KZTO','KMGZ']:
    print(s,'RF full',round(rf(P,s)['joint_p'],3),'heat',round(rf(P[P.heat==1],s)['joint_p'],3),'nonheat',round(rf(P[P.heat==0],s)['joint_p'],3))
    print(s,'IV heat',f(iv(P[P.heat==1],s)),'| nonheat',f(iv(P[P.heat==0],s)))
    print(s,'+Brent',f(iv(P,s,extra=['br','br_next'])),'| same-sample base',f(iv(P.dropna(subset=['br','br_next']),s)))
