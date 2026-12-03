import sys; sys.path.insert(0,'../sensitivity')
import numpy as np, pandas as pd
from scipy import stats
from iv import ctrl, resid, bartlett, nw_bw, ols_hac, INST, LN2
def iv(df,y,extra=(),inst=INST,x='log_pm25'):
    d=df.dropna(subset=[y,x]+list(inst)+list(extra)).reset_index(drop=True)
    C=ctrl(d)+list(extra); W=d[C].values.astype(float)
    # bandwidth as linearmodels: summed scores on full design
    Zall=np.hstack([W,d[inst].values.astype(float)]); xf=d[x].values.astype(float)
    xhf=Zall@np.linalg.lstsq(Zall,xf,rcond=None)[0]; Xh=np.hstack([W,xhf[:,None]])
    bb=np.linalg.lstsq(Xh,d[y].values,rcond=None)[0]; e0=d[y].values-np.hstack([W,xf[:,None]])@bb
    bw=nw_bw((Xh*e0[:,None]).sum(1))
    Y=resid(d[[y]].values.astype(float),W)[:,0]; X=resid(d[[x]].values.astype(float),W)[:,0]
    Z=resid(d[inst].values.astype(float),W); xh=Z@np.linalg.lstsq(Z,X,rcond=None)[0]
    b=(xh@Y)/(xh@X); e=Y-X*b; se=np.sqrt(bartlett((xh*e)[:,None],bw)[0,0])/abs(xh@X)
    return dict(n=len(d),b=b,se=se,p=2*(1-stats.norm.cdf(abs(b/se))),pd=b*LN2,sepd=se*LN2,
                bound=(abs(b)+1.645*se)*LN2,sdY=d[y].std())
def rf(df,y,extra=(),inst=INST,bw=5):
    d=df.dropna(subset=[y]+list(inst)+list(extra)).reset_index(drop=True)
    W=d[ctrl(d)+list(extra)].values.astype(float)
    Z=resid(d[inst].values.astype(float),W); Y=resid(d[[y]].values.astype(float),W)[:,0]
    b,se,V=ols_hac(Y,Z,bw); w=b@np.linalg.solve(V,b)
    return dict(n=len(d),joint_p=1-stats.chi2.cdf(w,len(inst)),**{f'p_{k}':2*(1-stats.norm.cdf(abs(b[i]/se[i]))) for i,k in enumerate(inst)})
