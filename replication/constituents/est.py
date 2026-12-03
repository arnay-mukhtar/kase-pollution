import sys; sys.path.insert(0,'../sensitivity')
import numpy as np, pandas as pd
from iv import tsls, lm_bw, ctrl, resid, ols_hac, INST, LN2
D=pd.read_csv('stock_panel.csv',parse_dates=['date'])
def run(y,df=D):
    d=df.dropna(subset=[y,'log_pm25']+INST).reset_index(drop=True)
    d=d.copy(); d['logret_']=d['logret']; d['logret']=d[y]
    bw=lm_bw(d); r=tsls(d,bw=bw)
    return dict(y=y,n=r['n'],b=r['b'],se=r['se'],t=r['b']/r['se'],bound=(abs(r['b'])+1.645*r['se'])*LN2,
                pd=r['b']*LN2,sepd=r['se']*LN2)
def rf(y,df=D):
    from scipy import stats
    d=df.dropna(subset=[y]+INST).reset_index(drop=True)
    W=d[ctrl(d)].values.astype(float); Z=resid(d[INST].values.astype(float),W); Y=resid(d[[y]].values.astype(float),W)[:,0]
    b,se,V=ols_hac(Y,Z,5); W_=b@np.linalg.solve(V,b); p=1-stats.chi2.cdf(W_,4)
    return dict(y=y,n=len(d),joint_p=p,**{f'p_{k}':2*(1-stats.norm.cdf(abs(b[i]/se[i]))) for i,k in enumerate(INST)})
rows=[run(y) for y in ['logret','eqw_all','KZAP','HSBK','KEGC','KZTO','KCEL','KZTK','CCBN','KMGZ','rD','rF','T2','T3','d_KZAP','d_HSBK','d_KZAPusd','d_HSBKusd','KZTKp']]
T=pd.DataFrame(rows).set_index('y')
pd.set_option('display.width',200)
print(T.round(4).to_string())
print()
print(pd.DataFrame([rf(y) for y in ['KZTO','KMGZ','KZAP','logret']]).set_index('y').round(3).to_string())
T.to_csv('results_T1_T3.csv')
