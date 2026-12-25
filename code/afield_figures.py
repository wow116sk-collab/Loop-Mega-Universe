#!/usr/bin/env python3
"""V3.36: the two acceleration figures of Part II, drawn again (the old ones had a y axis down to -1200 and -6000, so that the hump could not be seen).
Field A in flat space with matter, 3H^2 = 0.93/a^3 + rho_A in units of H0 and M_P (eq. of Part II), started at rest at a = 0.001; the start of the field is shot so that H = 1 at a = 1 (Omega_DE = 0.69).
Fig. a: V = m^2 A^2/2 with m = 1.0 H0 beside a constant push.  Fig. b: V = m^2 A^2/2 and V = V0 exp(-l A), both set to w0 = -0.86, beside the law of de Souza, Rodrigues & Alcaniz 2025 (arXiv:2504.16337), w = -1 + 0.109 a^10.37 (their best fit).
Writes afield_v4b.png and afield_v6b.png to the folder given (default: ../figs)."""
import sys,os,numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
Om=.31;OD=1-Om
def solve(V,dV,A0,aend=8.,a0=1e-3):
    """x = ln a; y = (A, A' = dA/dt)"""
    H=lambda x,y:np.sqrt((3*Om*np.exp(-3*x)+y[1]**2/2+V(y[0]))/3)
    s=solve_ivp(lambda x,y:[y[1]/H(x,y),-3*y[1]-dV(y[0])/H(x,y)],(np.log(a0),np.log(aend)),[A0,0.],rtol=1e-9,atol=1e-12,dense_output=True)
    def out(a):
        x=np.log(a);y=s.sol(x);K=y[1]**2/2;P=V(y[0]);return (K-P)/(K+P),-(3*Om*a**-3+(K+P)+3*(K-P))/6,H(x,y)          # w, (d2a/dt2)/a in H0^2, H
    return out
def quad(m,**k): f=lambda A0:solve(lambda A:m*m*A*A/2,lambda A:m*m*A,A0,1.01)(1.)[2]-1;A0=brentq(f,1.0,30.);return solve(lambda A:m*m*A*A/2,lambda A:m*m*A,A0,**k)
def expo(l,**k): f=lambda lv:solve(lambda A:np.exp(lv-l*A),lambda A:-l*np.exp(lv-l*A),0.,1.01)(1.)[2]-1;lv=brentq(f,-1.,4.);return solve(lambda A:np.exp(lv-l*A),lambda A:-l*np.exp(lv-l*A),0.,**k)
lcdm=lambda a:-Om*a**-3/2+OD
def numbers():
    q=quad(1.);w=[q(a)[0] for a in (.999,1.,1.001)];print(f'm = 1.0: w0 {w[1]:.3f}, wa {-(w[2]-w[0])/.002:.3f}; acceleration '+', '.join(f'a={a}: {q(a)[1]:+.2f}' for a in (.3,.7,1.,2.,4.)))
    a=np.linspace(.6,4,3401);ac=q(a)[1];print(f'   peak at a = {a[ac.argmax()]:.2f}, ends at a = {a[np.where(ac>0)[0][-1]]:.2f}')
    mq=brentq(lambda m:quad(m)(1.)[0]+.86,.6,1.4,xtol=1e-6);le=brentq(lambda l:expo(l)(1.)[0]+.86,.6,1.3,xtol=1e-6);out={}
    for n,f in (('square law',quad(mq)),('exponential',expo(le))):
        ac=f(a)[1];e=np.where(ac>0)[0][-1];out[n]=f;print(f'{n}: '+(f'm = {mq:.3f}' if n[0]=='s' else f'l = {le:.3f}')+f', w0 {f(1.)[0]:.3f}; peak at a = {a[ac.argmax()]:.2f} ({ac.max():.2f}); '+(f'ends at a = {a[e]:.2f}' if e<len(a)-1 else f'still {ac[-1]:+.3f} at a = 4'))
    return q,out
def draw(q,out,folder,done=lambda *a:None):
    import matplotlib.pyplot as plt
    blue,green,red,grey='#1f4e9c','#2a7f3f','#b3261e','#6B6B6B'
    fig,ax=plt.subplots(figsize=(6.6,3.3));a=np.geomspace(.3,8,900);ax.axhline(0,color=grey,lw=.8,zorder=0)
    ax.plot(a,lcdm(a),color=green,ls='--',lw=1.6);ax.plot(a,q(a)[1],color=blue,lw=2.2);ax.plot([1],[q(1.)[1]],'o',color=red,ms=7,zorder=5)
    ax.set_xscale('log');ax.set_xlim(.45,8);ax.set_ylim(-1.0,1.0);ax.set_xticks([.5,1,2,3,5,8]);ax.set_xticklabels(['0.5','1','2','3','5','8']);ax.minorticks_off()
    ax.set_xlabel('size of space $a$ (today = 1)');ax.set_ylabel(r'acceleration $\ddot a/a$ (in $H_0^2$)')
    ax.text(3.2,.75,'constant push: never falls',color=green,ha='left');ax.text(2.25,.24,'field $A$, $m=1.0\\,H_0$',color=blue,ha='left');ax.annotate('today',(1,q(1.)[1]),(.80,.72),color=red,ha='right',arrowprops=dict(arrowstyle='-',color=red,lw=.8))
    ax.text(1.03,.05,'above: speeding up',color=grey,ha='left');ax.text(1.03,-.13,'below: slowing down',color=grey,ha='left')
    p=os.path.join(folder,'afield_v4b.png');fig.savefig(p);done(fig,p);plt.close(fig)
    fig,(b,c)=plt.subplots(1,2,figsize=(6.9,3.1),layout='constrained');a=np.linspace(.3,1.5,500)
    b.axhline(-1,color=grey,lw=.8,ls=':');b.plot(a,out['square law'](a)[0],color=blue,lw=2);b.plot(a,out['exponential'](a)[0],color=green,lw=2,ls='--');z=-1+.109*a**10.37;b.plot(a[z<-.55],z[z<-.55],color=red,lw=1.8,ls=':');b.plot([1],[-.86],'k*',ms=10,zorder=5)
    b.set_xlim(.3,1.5);b.set_ylim(-1.03,-.55);b.set_xlabel('size of space $a$ (today = 1)');b.set_ylabel('$w$ of the push');b.set_title('The push itself')
    b.text(.33,-.60,'de Souza et al. (dotted)',color=red);b.text(.33,-.64,'square law, and',color=blue);b.text(.33,-.68,'exponential (dashed),',color=green);b.text(.33,-.72,'set to $-0.86$ today (star)',color='k')
    a=np.geomspace(.3,8,900);c.axhline(0,color=grey,lw=.8,zorder=0)
    for n,col,ls in (('square law',blue,'-'),('exponential',green,'--')): c.plot(a,out[n](a)[1],color=col,lw=2,ls=ls)
    c.set_xscale('log');c.set_xlim(.45,8);c.set_ylim(-1.0,.65);c.set_xticks([.5,1,2,3,5,8]);c.set_xticklabels(['0.5','1','2','3','5','8']);c.minorticks_off();c.set_xlabel('size of space $a$ (today = 1)');c.set_ylabel(r'acceleration $\ddot a/a$ (in $H_0^2$)');c.set_title('What it does to the widening')
    c.text(1.75,.36,'exponential (dashed)',color=green);c.text(1.7,-.22,'square law',color=blue)
    p=os.path.join(folder,'afield_v6b.png');fig.savefig(p);done(fig,p);plt.close(fig)
if __name__=='__main__':
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;plt.rcParams.update({'savefig.dpi':400,'savefig.bbox':'tight','font.size':8,'axes.labelsize':9,'axes.titlesize':9,'axes.titlelocation':'left','axes.spines.top':False,'axes.spines.right':False})
    f=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','figs');draw(*numbers(),f)
