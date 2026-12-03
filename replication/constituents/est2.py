import numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
from ivx import iv, rf, INST
P=pd.read_csv('stock_panel2.csv',parse_dates=['date'])
st=['KZAP','HSBK','KEGC','KZTO','KCEL','KZTK','CCBN','KMGZ']
f=lambda r:f"{r['pd']:+.3f} ({r['sepd']:.3f}) p={r['p']:.3f} N={r['n']}"
print('A1a REVERSAL: cumulative return close t-1 -> t+k, pp per doubling')
out=[]
for s in st:
    row={'stock':s}
    for h in range(6):
        r=iv(P,f'{s}_c{h}'); row[f'k{h}']=f"{r['pd']:+.3f} ({r['sepd']:.3f})"; out.append(dict(stock=s,k=h,**r))
    print(row)
pd.DataFrame(out).to_csv('A1a_reversal.csv',index=False)
print('\nA1b SEASON: reduced-form joint p (heating vs not), and IV by season')
for s in st+['logret']:
    a=rf(P[P.heat==1],s); b=rf(P[P.heat==0],s)
    ia=iv(P[P.heat==1],s); ib=iv(P[P.heat==0],s)
    print(f"{s:<6} heat: RF p={a['joint_p']:.3f} (n {a['n']}) IV {f(ia)} | non-heat: RF p={b['joint_p']:.3f} (n {b['n']}) IV {f(ib)}")
print('\nA1c BRENT controls')
for s in st+['logret']:
    base=iv(P.dropna(subset=['br','br_next']),s); r=iv(P,s,extra=['br','br_next'])
    rr=rf(P,s,extra=['br','br_next'])
    print(f"{s:<6} same-sample base {f(base)} | +Brent {f(r)} | RF joint p +Brent {rr['joint_p']:.3f}")
