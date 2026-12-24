#!/usr/bin/env python3
"""The push (field A, V = m^2 A^2 / 2, floor zero) against real distances: DESI DR2 galaxy distances, the first light in short form
(theta*, omega_b, omega_bc; appendix of arXiv:2503.14738) and four supernova sets, each in turn, and none. Answers one question: which field masses m do the data allow?
Usage: push_fit.py DATA   (DATA holds the public folders bao_data and sn_data of github.com/CobayaSampler)."""
import sys,json,numpy as np
from scipy.optimize import minimize
from scipy.interpolate import CubicSpline,RectBivariateSpline
from scipy.integrate import cumulative_simpson
D=sys.argv[1] if len(sys.argv)>1 else '/home/claude/data'
c=299792.458
# ---- 1. the field: A'' and Friedmann in x = ln a, units H0 = 1 and reduced Planck mass = 1; A_i is shot so that Omega_A(today) closes the sum
X=np.linspace(-6,0,601);h_=X[1]-X[0];OR=9.1e-5
def run(Ai,m,Om):
    y=np.array([Ai,0.]);A=np.empty(601);P=np.empty(601)
    def H2(x,A,p): return (Om*np.exp(-3*x)+OR*np.exp(-4*x)+m*m*A*A/6)/(1-p*p/6)
    def f(x,y):
        A,p=y;H=H2(x,A,p);dH=-.5*(3*Om*np.exp(-3*x)+4*OR*np.exp(-4*x))/H-.5*p*p
        return np.array([p,-(3+dH)*p-m*m*A/H])
    for i,x in enumerate(X):
        A[i],P[i]=y
        if i<600:
            k1=f(x,y);k2=f(x+h_/2,y+h_/2*k1);k3=f(x+h_/2,y+h_/2*k2);k4=f(x+h_,y+h_*k3);y=y+h_/6*(k1+2*k2+2*k3+k4)
    H=H2(X,A,P);return (H*P*P/2+m*m*A*A/2)/3,H,(H*P*P/2-m*m*A*A/2)/(H*P*P/2+m*m*A*A/2)
def shoot(m,Om):
    OD=1-Om-OR;lo,hi=1e-3,None;a=np.sqrt(6*OD)/m
    g=lambda a:run(a,m,Om)[0][-1]-OD
    lo,hi=a,a*1.3
    while g(hi)<0: hi*=1.4
    for _ in range(40):
        mid=(lo+hi)/2
        if g(mid)<0: lo=mid
        else: hi=mid
        if hi-lo<1e-7*hi: break
    return (lo+hi)/2
MS=np.array([.05,.2,.35,.5,.65,.8,.95,1.1,1.3,1.5,1.7,1.9,2.1]);OS=np.array([.27,.295,.32,.345,.37])
T=np.empty((len(MS),len(OS),601));W0=np.empty((len(MS),len(OS)));AI=W0.copy()
for i,m in enumerate(MS):
    for j,o in enumerate(OS):
        AI[i,j]=shoot(m,o);r,H,w=run(AI[i,j],m,o);T[i,j]=np.log(r/r[-1]);W0[i,j]=w[-1]
sp=CubicSpline(MS,T,axis=0)
def lnf(m,Om):
    t=sp(max(m,.05));return CubicSpline(OS,t,axis=0)(Om)
w0=RectBivariateSpline(MS,OS,W0,kx=3,ky=3);ai=RectBivariateSpline(MS,OS,AI,kx=3,ky=3)
# ---- 2. distances
zf=np.concatenate([np.linspace(0,3,601),np.geomspace(3.01,1200,900)])
def E2(z,Om,Or,m):
    x=-np.log1p(z);l=np.interp(x,X,lnf(m,Om)) if m>0 else 0.
    return Om*(1+z)**3+Or*(1+z)**4+(1-Om-Or)*np.exp(l)
def theory(p,m):
    Om,h,wb=p;Or=4.184e-5/h**2;E=np.sqrt(E2(zf,Om,Or,m));I=cumulative_simpson(1/E,x=zf,initial=0);wm=Om*h*h
    wbc=wm-.00064
    zs=1048*(1+.00124*wb**-.738)*(1+.0783*wb**-.238/(1+39.5*wb**.763)*wm**(.56/(1+21.1*wb**1.81)))   # Hu & Sugiyama 1996
    a=np.geomspace(1e-9,1/(1+zs),1500);la=np.log(a);R=3e4*wb/2.473e-5*2.473e-5*a if 0 else 31500*wb*(2.7255/2.7)**-4*a
    cs=1/np.sqrt(3*(1+R));Hh=100*np.sqrt(wm*a**-3+4.184e-5*a**-4)
    rs=cumulative_simpson(cs*c/(a*Hh),x=la,initial=0)[-1]+cs[0]*c/(a[0]*Hh[0])
    DMs=c/(100*h)*np.interp(zs,zf,I);rd=147.05*(wb/.02236)**-.13*(wbc/.1432)**-.23
    return E,I,CAL*rs/DMs,rd,wbc
CAL=1.;_=theory((.3153,.6736,.02237),0)[2];CAL=.0104110/_            # one number: the short formula is set to Planck 2018's own theta*
MU=np.array([.01041,.02223,.14208]);IC=np.linalg.inv(1e-9*np.array([[.006621,.12444,-1.1929],[.12444,21.344,-94.001],[-1.1929,-94.001,1488.4]]))
B=[l.split() for l in open(f'{D}/bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt') if l[0]!='#']
bz=np.array([float(b[0]) for b in B]);bv=np.array([float(b[1]) for b in B]);bk=[b[2] for b in B];BI=np.linalg.inv(np.loadtxt(f'{D}/bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt'))
def chi_bc(p,m):
    E,I,th,rd,wbc=theory(p,m);h=p[1];DM=c/(100*h)*np.interp(bz,zf,I);DH=c/(100*h)/np.interp(bz,zf,E)
    t=np.array([{'DM_over_rs':M,'DH_over_rs':Hh,'DV_over_rs':(bzz*M*M*Hh)**(1/3)}[k]/rd for k,M,Hh,bzz in zip(bk,DM,DH,bz)])
    d=t-bv;q=np.array([th,p[2],wbc])-MU;return d@BI@d,q@IC@q,I
# ---- 3. supernovae; the unknown brightness is taken out exactly
def sn(name):
    if name=='Pantheon+':
        r=[l.split() for l in open(f'{D}/sn_data/PantheonPlus/Pantheon+SH0ES.dat')];H=r[0];r=r[1:];g=lambda k:np.array([float(x[H.index(k)]) for x in r])
        z,zh,mu=g('zHD'),g('zHEL'),g('m_b_corr');n=len(z);C=np.loadtxt(f'{D}/sn_data/PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov')[1:].reshape(n,n);k=z>.01;z,zh,mu,C=z[k],zh[k],mu[k],C[np.ix_(k,k)];Ci=np.linalg.inv(C)
    elif name=='Union3':
        r=[l.split() for l in open(f'{D}/sn_data/Union3/lcparam_full.txt') if l[0]!='#'];z=np.array([float(x[1]) for x in r]);zh=np.array([float(x[2]) for x in r]);mu=np.array([float(x[4]) for x in r])
        C=np.loadtxt(f'{D}/sn_data/Union3/mag_covmat.txt');C=C[1:] if C.size==len(z)**2+1 else C.ravel();Ci=np.linalg.inv(C.reshape(len(z),-1))
    elif name=='DES year 5':
        r=[l.strip().split(',') for l in open(f'{D}/sn_data/DESY5/DES-SN5YR_HD.csv')];H=r[0];r=r[1:];g=lambda k:np.array([float(x[H.index(k)]) for x in r])
        z,zh,mu=g('zHD'),g('zHEL'),g('MU');C=np.loadtxt(f'{D}/sn_data/DESY5/covsys_000.txt');C=C[1:].reshape(len(z),-1)+np.diag(g('MUERR_FINAL')**2);Ci=np.linalg.inv(C)
    else:
        r=[l.strip().split(',') for l in open(f'{D}/sn_data/DES-Dovekie/DES-Dovekie_HD.csv')];H=r[0];r=[x for x in r[1:] if len(x)==len(H)];g=lambda k:np.array([float(x[H.index(k)]) for x in r])
        z,zh,mu=g('zHD'),g('zHEL'),g('MU');Z=np.load(f'{D}/sn_data/DES-Dovekie/covtot_inv_000.npz');n=int(Z['nsn'][0])
        v=np.ravel(Z['cov']).astype(float);Ci=np.zeros((n,n));Ci[np.triu_indices(n)]=v;Ci=Ci+Ci.T-np.diag(np.diag(Ci))
        assert n==len(z),(n,len(z))
    one=Ci.sum(1);return z,zh,mu,Ci,one,one.sum()
def chi_sn(S,I):
    z,zh,mu,Ci,one,s=S;d=mu-5*np.log10((1+zh)*np.interp(z,zf,I));return d@Ci@d-(d@one)**2/s
if __name__=='__main__':
    out={}
    for name in ('no supernovae','Pantheon+','Union3','DES year 5','DES re-analysis (Dovekie)'):
        S=None if name[0]=='n' else sn(name)
        def tot(p,m):
            if not(.27<p[0]<.37 and .55<p[1]<.8 and .02<p[2]<.025): return 1e6
            a,b,I=chi_bc(p,m);return a+b+(chi_sn(S,I) if S else 0)
        def best(m,p0): r=minimize(tot,p0,args=(m,),method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-4,initial_simplex=[p0,[p0[0]+.006,*p0[1:]],[p0[0],p0[1]-.006,p0[2]],[p0[0],p0[1],p0[2]+1e-4]]));return r.fun,r.x
        L,pl=best(0,[.303,.68,.0224]);g=[];p=list(pl)
        M=np.array([.1,.3,.45,.6,.7,.8,.9,1.,1.1,1.2,1.35,1.5,1.7,1.9])
        for m in M: f,p=best(m,list(p));g.append((f,*p))
        g=np.array(g);s=CubicSpline(M,g[:,0]);mm=np.linspace(.1,1.9,1801);v=s(mm);i=v.argmin();ok1=mm[v<v[i]+1];ok2=mm[v<v[i]+4];o=np.interp(mm[i],M,g[:,1]);H=100*np.interp(mm[i],M,g[:,2])
        k=list(M).index(.8)
        print(f"{name}: LCDM chi2 {L:.1f} (Om {pl[0]:.4f}, H0 {100*pl[1]:.2f}) | best m {mm[i]:.2f} H0, chi2 lower by {L-v[i]:.1f}, Om {o:.4f}, H0 {H:.2f}, w0 {w0(mm[i],o)[0,0]:.3f}, A_i {ai(mm[i],o)[0,0]:.2f} | 68%: {ok1[0]:.2f}-{ok1[-1]:.2f}, 95%: {ok2[0]:.2f}-{ok2[-1]:.2f} | at m=0.8: {L-g[k,0]:+.1f} below LCDM, {g[k,0]-v[i]:.1f} above best, H0 {100*g[k,2]:.2f}",flush=True)
        out[name]=dict(best=float(mm[i]),gain=float(L-v[i]),lo2=float(ok2[0]),hi2=float(ok2[-1]))
