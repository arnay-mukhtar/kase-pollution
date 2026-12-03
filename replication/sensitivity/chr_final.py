from iv import *
import json
r=fit(D); b,se,xh,X,Z,Y=r['b'],r['se'],r['xh'],r['X'],r['Z'],r['Y']
A=(xh@Z)/(xh@X); sd=Z.std(0); z=1.645
P,L,LSE,SEB=0.194,0.542,0.178,0.063
# shift in beta per 1 bp-per-SD direct effect of each instrument, signed so that
# negative direct effect (instrument up -> returns down) is 'unfavourable'
k=A*0.01/sd            # beta_adj = b - A*gamma; gamma=-0.01/sd -> beta_adj = b + k
print('k per bp/SD',dict(zip(INST,k.round(4))))
kb=abs(k[0]); kall=np.abs(k).sum()
def lowbound(shift): return max(0,-(b-shift-z*se))*LN2   # largest negative effect not rejected, pp/doubling
res={}
for name,kk in [('blh',kb),('all',kall)]:
    d_prop=(P/LN2-abs(b)-z*se)/kk
    # linear transport t = (L - |beta_adj| ln2)/comb ; comb from paper
    comb=np.sqrt(LSE**2+(se*LN2)**2)
    d_lin=((L-1.96*comb)/LN2-abs(b))/kk
    res[name]=dict(prop=d_prop,lin=d_lin,comb=comb)
    print(name,'breakpoint bp/SD: bound reaches 0.194 at',round(d_prop,2),'| linear rejection lost at',round(d_lin,2))
print('linear t at 0:',round((L-abs(b)*LN2)/res['blh']['comb'],2))
# bounds at weather-size violations (BLH only)
W=D[ctrl(D)].astype(float)
wx={}
for w in WEATHER:
    base=np.hstack([W.drop(columns=[w]).values,D[INST].values])
    yy=resid(D[['logret']].values.astype(float),base)[:,0]; ww=resid(D[[w]].values.astype(float),base)[:,0]
    bb,ss,_=ols_hac(yy,ww[:,None],r['bw']); wx[w]=(100*bb[0]*ww.std(),100*ss[0]*ww.std())
    print(f'{w:<11}{wx[w][0]:6.2f} bp/SD (SE {wx[w][1]:.2f})')
for w,(m,_) in wx.items():
    print(w,'bound if BLH direct effect = |%s|:'%w, round(lowbound(kb*abs(m)),3),
          'linear t:',round((L-abs(b-kb*abs(m)*-1)*LN2)/res['blh']['comb'],2) )
# LTZ breakpoints (prior N(0,s^2) per SD)
from scipy.optimize import brentq
def ltz(s,w):
    Om=np.diag((w*s*0.01/sd)**2); v=se**2+A@Om@A
    return (abs(b)+z*np.sqrt(v))*LN2
for name,w in [('blh',np.array([1,0,0,0])),('all',np.ones(4))]:
    print('LTZ',name,'prior SD at which bound=0.194:',round(brentq(lambda s:ltz(s,w)-P,1e-6,50),2),'bp/SD')
print('resid SD',dict(zip(INST,sd.round(3))),'raw SD log_blh',round(D.log_blh.std(),3))
print('sd returns',round(D.logret.std(),3))
json.dump(dict(b=b,se=se,k=list(k),sd=list(sd),wx=wx,res=res),open('chr_out.json','w'),default=float)
