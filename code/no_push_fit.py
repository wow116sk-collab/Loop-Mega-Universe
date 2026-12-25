#!/usr/bin/env python3
"""Topic 90: no push at all.  Can the lagging of what is held by its own weight take the place of field A in C11?  (author's picture of 25 December 2026, topic 89; the worked-out model is the timescape of Wiltshire 2007, 2009, on the averages of Buchert 2000)
Space is made of flat walls and empty, widening voids; f = share of the volume that is void.  No dark energy.  Same data and same number of free numbers (three) as a constant push, and the same tables as push_fit.py.
Late times: the exact tracker solution (Wiltshire 2009).  With the first light: the equations of Duley, Nazer & Wiltshire 2013 (matter and radiation), integrated here.
Matter and light at the first light are the measured ones (omega_b, omega_bc, theta* in the short form of arXiv:2503.14738), so the ruler is made by the same physics; only what comes later differs.
Usage: no_push_fit.py DATA   (bao_data and sn_data of github.com/CobayaSampler).  push_fit.py beside it or in LMU_CODE.  Two to four minutes."""
import sys,os,numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.optimize import minimize,minimize_scalar,brentq
from scipy.interpolate import CubicSpline
sys.path.insert(0,os.environ.get('LMU_CODE',os.path.dirname(os.path.abspath(__file__))))
import push_fit as F
c=299792.458;zf=F.zf;wR=4.184e-5
# ---- 1. tracker: everything from f0 (units: bare Hubble rate today = 1)
def tracker(f0):
    b=2*(1-f0)*(2+f0)/(9*f0);fv=lambda t:3*f0*t/(3*f0*t+(1-f0)*(2+f0));t0=(2+f0)/3
    t=np.concatenate([np.geomspace(1e-7,.02,1200),np.linspace(.02,t0,3001)[1:]]);f=fv(t);z=(2+f)*f**(1/3)/(3*f0**(1/3)*t)-1
    B=b**(1/3);s=t**(1/3);G=2*s+B/6*np.log((s+B)**2/(s*s-B*s+B*B))+B/np.sqrt(3)*np.arctan((2*s-B)/(np.sqrt(3)*B));DM=(1+z)*s*s*(G[-1]-G);H=(4*f*f+f+4)/(6*t)
    z=z[::-1];z[0]=0.;return np.interp(zf,z,DM[::-1]),np.interp(zf,z,H[::-1]),(4*f0*f0+f0+4)/(2*(2+f0)),b                          # D_M, dressed H(z), dressed H0 / bare H0
# ---- 2. with radiation.  units: size = 1 and H^2 = 1/a^3 + 1/a^4 where matter and light weigh the same
def full(la,wm):
    """la = ln alpha^2; wm = matter at the first light, as omega_m.  returns D_M(z) and H(z) in Mpc and km/s/Mpc on zf, f0, H0 dressed and bare, lapse, ages"""
    al=np.exp(la);xe=wm/wR;U=100*np.sqrt(wm)*xe**1.5
    def parts(N,L,u):
        a=np.exp(N);f=np.exp(L);p=u*f;H=np.sqrt(a**-3+a**-4+al*f**(1/3)/a**2-p*p/(9*f*(1-f)));return a,f,p,H,H/(H-p/(3*(1-f)))
    def rhs(N,y):
        L,u=y[:2];a,f,p,H,g=parts(N,L,u);dp=(-p*p*(2*f-1)/(2*f*(1-f))-3*H*p+1.5*al*f**(1/3)*(1-f)/a**2)/H
        return [u/H,dp/f-u*u/H,1/H,1/(H*g*(1-f)**(1/3)*a),1/(H*g)]
    Ni=np.log(1e-3);a=1e-3;f=(.2*al*a*a)**1.5;t=a*a/2
    end=lambda N,y:N-np.log(xe*parts(N,y[0],y[1])[4]);end.terminal=True;end.direction=1
    s=solve_ivp(rhs,(Ni,np.log(xe)+1.5),[np.log(f),1.5/t,t,0.,t],method='LSODA',rtol=1e-8,atol=1e-10,events=end,dense_output=True)
    if not len(s.t_events[0]): return None
    N0=s.t_events[0][0];N=np.concatenate([np.linspace(N0-7.6,N0-1.5,900),np.linspace(N0-1.5,N0,1400)[1:]]);y=s.sol(N);a,f,p,H,g=parts(N,y[0],y[1]);z=np.exp(N0-N)*g/g[-1]-1
    DM=(1+z)*a*(1-f)**(1/3)*(y[3,-1]-y[3])*c/U*1.;Hd=(g*H-H*np.gradient(g,N,edge_order=2))*U;z=z[::-1];z[0]=0.
    return np.interp(zf,z,DM[::-1]),np.interp(zf,z,Hd[::-1]),f[-1],Hd[-1],H[-1]*U,g[-1],y[2,-1]/U*977.8,y[4,-1]/U*977.8
def early(wm,wb):
    """z*, sound horizon at the first light and ruler: the formulas of push_fit.py, which hold for the early, even universe"""
    wbc=wm-.00064;zs=1048*(1+.00124*wb**-.738)*(1+.0783*wb**-.238/(1+39.5*wb**.763)*wm**(.56/(1+21.1*wb**1.81)))
    a=np.geomspace(1e-9,1/(1+zs),1500);R=31500*wb*(2.7255/2.7)**-4*a;cs=1/np.sqrt(3*(1+R));Hh=100*np.sqrt(wm*a**-3+wR*a**-4)
    rs=cumulative_simpson(cs*c/(a*Hh),x=np.log(a),initial=0)[-1]+cs[0]*c/(a[0]*Hh[0]);return zs,rs,147.05*(wb/.02236)**-.13*(wbc/.1432)**-.23,wbc
def bao(DM,DH,s=1.):
    M=np.interp(F.bz,zf,DM);Hh=np.interp(F.bz,zf,DH);t=s*np.array([{'DM_over_rs':m,'DH_over_rs':h,'DV_over_rs':(z*m*m*h)**(1/3)}[k] for k,m,h,z in zip(F.bk,M,Hh,F.bz)]);return t
def bao_free(DM,DH):
    t=bao(DM,DH);A=t@F.BI@t;B=t@F.BI@F.bv;s=B/A;d=s*t-F.bv;return d@F.BI@d,s
def cut(S,zmin):
    z,zh,mu,Ci,one,s=S;k=z>zmin
    if k.all(): return S
    C=np.linalg.inv(Ci)[np.ix_(k,k)];Ci=np.linalg.inv(C);one=Ci.sum(1);return z[k],zh[k],mu[k],Ci,one,one.sum()
def lcdm(Om): E=np.sqrt(Om*(1+zf)**3+1-Om);return cumulative_simpson(1/E,x=zf,initial=0),1/E
def one(fun,lo,hi):
    x=np.linspace(lo,hi,25);v=np.array([fun(i) for i in x]);i=np.clip(v.argmin(),1,23);r=minimize_scalar(fun,bounds=(x[i-1],x[i+1]),method='bounded',options=dict(xatol=1e-5));m=r.fun
    g=lambda y:fun(y)-m-1;a=brentq(g,lo,r.x) if g(lo)>0 else np.nan;b=brentq(g,r.x,hi) if g(hi)>0 else np.nan;return r.x,a-r.x,b-r.x,m
if __name__=='__main__':
    P=lambda *a:print(*a,flush=True)
    P('0. CHECKS')
    d,h,r,b=tracker(.695);P(f'   tracker f0 = 0.695: dressed over bare H0 {r:.4f}: bare 50.1 gives {50.1*r:.1f} (Duley et al. 2013: 61.7), lapse {(2.695)/2:.3f} (1.348)')
    q=lambda f:-(1-f)*(8*f**3+39*f*f-12*f-8)/(4+f+4*f*f)**2;zacc=(lambda f:(2+f)*f**(1/3)/(3*.695**(1/3)*(f*(1-.695)*2.695/(3*.695*(1-f))))-1)(brentq(q,.4,.8));P(f'   speeding up, as read by us, starts at void share {brentq(q,.4,.8):.3f}, z = {zacc:.2f} (Duley et al.: 0.46); today it reads q = {q(.695):+.3f}')
    wm=.5*(1-.695)*2.695*.501**2;la=brentq(lambda x:full(x,wm)[2]-.695,-12,-2);x=full(la,wm);P(f'   with radiation, the same model: f0 {x[2]:.3f}, H0 {x[3]:.1f}, bare {x[4]:.1f}, lapse {x[5]:.3f}, ages {x[6]:.1f} and {x[7]:.1f} billion years (Duley et al.: 17.5, 14.2)')
    dd=x[0][(zf>.01)&(zf<3)]/(tracker(.695)[0][(zf>.01)&(zf<3)]*c/x[4]);P(f'   distances with radiation over tracker, z below 3: {dd.min():.4f} to {dd.max():.4f}')
    e=early(wm,.030*.501**2*1.348**3);P(f'   its first light: 100 theta* = {100*F.CAL*e[1]/np.interp(e[0],zf,x[0]):.3f} (measured 1.041)')
    SN={k:F.sn(k) for k in ('Pantheon+','Union3','DES year 5','DES re-analysis (Dovekie)')}
    P('1. EACH KIND OF DATA ALONE, late times only (ruler and brightness free): void share f0 and chi2; constant push beside it')
    LT=lambda f:tracker(f)[:2]
    res={}
    a=one(lambda f:bao_free(LT(f)[0],1/LT(f)[1])[0],.3,.9);b=one(lambda o:bao_free(*lcdm(o))[0],.15,.6);P(f'   galaxies DESI DR2, {len(F.bv)} numbers: f0 {a[0]:.3f} {a[1]:+.3f} {a[2]:+.3f}, chi2 {a[3]:.1f} | constant: Om {b[0]:.3f}, chi2 {b[3]:.1f} | no push is worse by {a[3]-b[3]:+.1f}');res['bao']=a
    for zmin in (.01,.033):
        for k,S in SN.items():
            T=cut(S,zmin);a=one(lambda f:F.chi_sn(T,LT(f)[0]),.3,.95);b=one(lambda o:F.chi_sn(T,lcdm(o)[0]),.1,.6);s=np.hypot((a[2]-a[1])/2,(res['bao'][2]-res['bao'][1])/2)
            P(f"   {k}, z > {zmin} ({len(T[0])}): f0 {a[0]:.3f} {a[1]:+.3f} {a[2]:+.3f}, chi2 {a[3]:.1f} | constant: Om {b[0]:.3f}, chi2 {b[3]:.1f} | no push {a[3]-b[3]:+.1f} | away from the galaxies' f0 by {abs(a[0]-res['bao'][0])/s:.1f} sigma")
    P('2. GALAXIES AND EXPLODING STARS TOGETHER, ruler still free')
    for k,S in SN.items():
        f=lambda f0:(lambda d,h:bao_free(d,1/h)[0]+F.chi_sn(S,d))(*LT(f0));a=one(f,.3,.95);b=one(lambda o:(lambda d,h:bao_free(d,h)[0]+F.chi_sn(S,d))(*lcdm(o)),.1,.6);P(f'   {k}: f0 {a[0]:.3f} {a[1]:+.3f} {a[2]:+.3f}, chi2 {a[3]:.1f} | constant {b[3]:.1f} (Om {b[0]:.3f}) | no push {a[3]-b[3]:+.1f}')
    P('3. WITH THE FIRST LIGHT (three numbers) and its ruler; three free numbers on both sides')
    def cmb(p):
        x=full(p[0],p[1]) if -14<p[0]<0 and .08<p[1]<.2 and .015<p[2]<.03 else None
        if x is None: return None
        zs,rs,rd,wbc=early(p[1],p[2]);q=np.array([F.CAL*rs/np.interp(zs,zf,x[0]),p[2],wbc])-F.MU;t=bao(x[0],c/x[1],1/rd)-F.bv;return q@F.IC@q,t@F.BI@t,x
    def fit(S,use_bao=True):
        def tot(p):
            r=cmb(p);return 1e6 if r is None else r[0]+(r[1] if use_bao else 0)+(F.chi_sn(S,r[2][0]) if S else 0)
        best=None
        for l0 in (-6.5,-5.5):
            r=minimize(tot,[l0,.1427,.0222],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-3,maxiter=900,initial_simplex=[[l0,.1427,.0222],[l0+.3,.1427,.0222],[l0,.139,.0222],[l0,.1427,.0225]]))
            if best is None or r.fun<best.fun: best=r
        return best
    r=fit(None,False);k=cmb(r.x);x=k[2];P(f'   first light alone: f0 {x[2]:.3f}, H0 {x[3]:.1f} (bare {x[4]:.1f}), age {x[7]:.1f} billion years, chi2 {r.fun:.1f} (three numbers, three free); the galaxies then give chi2 {k[1]:.0f} for {len(F.bv)} numbers');fc=x[2]
    for n,S in [('no exploding stars',None)]+list(SN.items()):
        r=fit(S);k=cmb(r.x);x=k[2]
        def tl(p,m=0): return 1e6 if not(.25<p[0]<.4 and .55<p[1]<.8 and .02<p[2]<.025) else (lambda a,b,I:a+b+(F.chi_sn(S,I) if S else 0))(*F.chi_bc(p,m))
        o=[minimize(tl,[.305,.68,.0224],args=(m,),method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-4)).fun for m in (0,.8)];sn=F.chi_sn(S,x[0]) if S else 0
        P(f'   {n}: no push chi2 {r.fun:.1f} (first light {k[0]:.1f}, galaxies {k[1]:.1f}, stars {sn:.1f}), f0 {x[2]:.3f}, H0 {x[3]:.1f} | constant push {o[0]:.1f} | field A at 0.8 {o[1]:.1f} | no push against constant {r.fun-o[0]:+.1f}, against field A {r.fun-o[1]:+.1f}')
