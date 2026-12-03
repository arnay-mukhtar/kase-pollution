import json,numpy as np,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
o=json.load(open('chr_out.json')); b,se=o['b'],o['se']; k=np.array(o['k']); LN2=np.log(2)
kb=abs(k[0]); ka=np.abs(k).sum()
x=np.linspace(-8,4,601)
def y(kk): 
    badj=b+kk*np.minimum(x,0)*1+kk*np.maximum(x,0)   # signed: x<0 unfavourable
    return np.maximum(0,(-badj+1.645*se))*LN2
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans'})
fig,ax=plt.subplots(figsize=(6.2,3.6))
ax.grid(color='0.9',lw=0.6); ax.set_axisbelow(True)
ax.plot(x,y(kb),color='#3b5b92',lw=1.8,label='Boundary layer height only')
ax.plot(x,y(ka),color='#3b5b92',lw=1.2,ls=':',label='All four instruments, worst-case signs')
for v,l in [(0.194,'Benchmark, proportional (0.194)'),(0.542,'Benchmark, linear (0.542)')]:
    ax.axhline(v,color='0.45',lw=0.9,ls='--'); ax.text(3.9,v+0.012,l,ha='right',va='bottom',fontsize=7.5,color='0.3')
ax.axvline(0,color='0.6',lw=0.8)
ax.plot([0],[ (-b+1.645*se)*LN2],'o',color='crimson',ms=5,zorder=5)
ax.text(0.2,0.158,'Reported bound, 0.152',fontsize=7.5,color='crimson',va='bottom')
wx={'Precipitation':6.73,'Radiation, wind':4.85,'Temperature':1.78}
for i,(n,m) in enumerate(wx.items()):
    ax.plot([-m,-m],[0,0.03],color='0.35',lw=0.9)
    ax.text(-m,0.035+0.0*i,n,rotation=90,fontsize=6.5,ha='center',va='bottom',color='0.3')
ax.set_xlim(-8,4); ax.set_ylim(0,0.62)
ax.set_xlabel('Direct effect of the instrument on returns (basis points per s.d.)\n'
              '$\\leftarrow$ pushes the estimate more negative                        pushes it toward zero $\\rightarrow$',fontsize=8)
ax.set_ylabel('Largest negative effect not rejected\n(pp per doubling of PM$_{2.5}$)',fontsize=8)
ax.legend(loc='upper left',fontsize=7.5,frameon=False)
fig.tight_layout(); fig.savefig('fig6_sensitivity.pdf'); fig.savefig('fig6.png',dpi=110)
print('bound at 0',round((-b+1.645*se)*LN2,3))
