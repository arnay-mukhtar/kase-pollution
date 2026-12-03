import numpy as np, pandas as pd
LN2=np.log(2)
D=pd.read_csv('../panel_cds.csv',parse_dates=['date'])
D=D.sort_values('date').reset_index(drop=True)
INST=["log_blh","u","v","pressure"]
WEATHER=["temp","precip","wind_speed","cloud","radiation"]
def ctrl(df):
    c=list(WEATHER)+[f"mo_{m}" for m in sorted(df.month.unique())[1:]]
    c+=[f"dw_{d}" for d in sorted(df.dow.unique())[1:]]
    c+=[f"yr_{y}" for y in sorted(df.year.unique())[1:]]
    c+=[x for x in ["lockdown","qantar"] if df[x].nunique()>1]
    keep=[]
    for x in c:
        M=df[["const"]+keep+[x]].astype(float).values
        if np.linalg.matrix_rank(M)==M.shape[1]: keep.append(x)
    return ["const"]+keep
def resid(A,W):
    return A-W@np.linalg.lstsq(W,A,rcond=None)[0]
def bartlett(S,bw):
    # S: n x k scores
    n=len(S); V=S.T@S
    for l in range(1,bw+1):
        w=1-l/(bw+1); G=S[l:].T@S[:-l]; V+=w*(G+G.T)
    return V
def nw_bw(u):
    # linearmodels kernel_optimal_bandwidth (Newey-West 1994), bartlett
    n=len(u); m=int(np.ceil(4*(n/100)**(2/9)))
    s=[u[i:]@u[:n-i] if i else u@u for i in range(m+1)]
    s=np.array(s)/n
    s0=s[0]+2*s[1:].sum(); s1=2*(np.arange(1,m+1)*s[1:]).sum()
    g=1.1447*((s1/s0)**2)**(1/3)
    return min(int(np.ceil(g*n**(1/3))),n-1)
def tsls(df,inst=INST,y='logret',x='log_pm25',bw=None):
    df=df.dropna(subset=[y,x]+inst)
    W=df[ctrl(df)].astype(float).values
    Y=resid(df[[y]].values.astype(float),W)[:,0]
    X=resid(df[[x]].values.astype(float),W)[:,0]
    Z=resid(df[inst].values.astype(float),W)
    pi=np.linalg.lstsq(Z,X,rcond=None)[0]; xh=Z@pi
    b=(xh@Y)/(xh@X); e=Y-X*b
    s=xh*e
    if bw is None: bw=nw_bw(s)
    V=bartlett(s[:,None],bw)[0,0]/(xh@X)**2
    return dict(b=b,se=np.sqrt(V),n=len(df),bw=bw,X=X,Y=Y,Z=Z,xh=xh,e=e,W=W,pi=pi)
if __name__=='__main__':
    print(len(D))
    for bw in [None,0,5,6,7,8,10,13]:
        r=tsls(D,bw=bw); print(bw,r['bw'],round(r['b'],4),round(r['se'],4),
          'bound',round((abs(r['b'])+1.645*r['se'])*LN2,3))

def lm_bw(df,inst=INST,y='logret',x='log_pm25'):
    W=df[ctrl(df)].values.astype(float); Zf=df[inst].values.astype(float)
    Zall=np.hstack([W,Zf]); xf=df[x].values.astype(float)
    xhf=Zall@np.linalg.lstsq(Zall,xf,rcond=None)[0]
    Xh=np.hstack([W,xhf[:,None]])
    bb=np.linalg.lstsq(Xh,df[y].values,rcond=None)[0]
    # 2SLS coefs: regress y on xhat-design; residual uses actual x
    e=df[y].values-np.hstack([W,xf[:,None]])@bb
    return nw_bw((Xh*e[:,None]).sum(1))
def fit(df,inst=INST,**k):
    df=df.dropna(subset=['logret','log_pm25']+inst).reset_index(drop=True)
    return tsls(df,inst=inst,bw=lm_bw(df,inst),**k)
def ols_hac(y,Xm,bw):
    b=np.linalg.lstsq(Xm,y,rcond=None)[0]; e=y-Xm@b
    B=np.linalg.inv(Xm.T@Xm); V=B@bartlett(Xm*e[:,None],bw)@B
    return b,np.sqrt(np.diag(V)),V
