import numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
from ivx import iv, rf
P=pd.read_csv('stock_panel2.csv',parse_dates=['date'])
st=['KZAP','HSBK','KEGC','KZTO','KCEL','KZTK','CCBN','KMGZ']
print('A2 VOLUME: log share volume on instrumented log PM2.5; coefficient x ln2 = log-points per doubling (x100 = %)')
rows=[]
for s in st:
    r=iv(P,f'{s}_lv',extra=[f'{s}_lv_l{j}' for j in range(1,6)]); rows.append(dict(y=s,**r))
for g in ['vD','vF','vDF']:
    r=iv(P,g,extra=[f'{g}_l{j}' for j in range(1,6)]); rows.append(dict(y=g,**r))
T=pd.DataFrame(rows).set_index('y'); T.to_csv('A2_volume.csv')
for y,r in T.iterrows():
    unit='SD' if y.startswith('v') else 'log pts'
    print(f"{y:<5} per doubling {r['pd']:+.3f} ({r['sepd']:.3f}) {unit}  p={r['p']:.3f} N={int(r['n'])}  bound {r['bound']:.3f}")
print('\nA3 LONDON TIMING: midday proxy vs close')
rows=[]
for a,b in [('T3','T3m'),('d_KZAP','d_KZAP_m'),('d_HSBK','d_HSBK_m')]:
    r1=iv(P,a); r2=iv(P,b); rows+= [dict(y=a,**r1),dict(y=b,**r2)]
    print(f"{a:<7} close : {r1['pd']:+.3f} ({r1['sepd']:.3f}) p={r1['p']:.3f} bound {r1['bound']:.3f} SD(y) {r1['sdY']:.3f} N {r1['n']}")
    print(f"{b:<7} midday: {r2['pd']:+.3f} ({r2['sepd']:.3f}) p={r2['p']:.3f} bound {r2['bound']:.3f} SD(y) {r2['sdY']:.3f} N {r2['n']}")
pd.DataFrame(rows).to_csv('A3_timing.csv',index=False)
