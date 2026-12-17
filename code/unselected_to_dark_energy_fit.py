# unselected_to_dark_energy_fit.py (numpy, scipy) - fit of topic 31's production histories to DESI DR2 BAO + compressed CMB
# Data: CobayaSampler/bao_data desi_bao_dr2 (ALL_GCcomb mean and cov); CMB prior: DESI DR2 paper II, Appendix A.
import sys, numpy as np
from scipy.integrate import cumulative_trapezoid, quad
from scipy.optimize import minimize
D=sys.argv[1] if len(sys.argv)>1 else "bao_data/desi_bao_dr2"
rows=[l.split() for l in open(D+"/desi_gaussian_bao_ALL_GCcomb_mean.txt") if l[0]!="#"]
zb=np.array([float(r[0]) for r in rows]); vb=np.array([float(r[1]) for r in rows]); qb=[r[2] for r in rows]
Cb=np.loadtxt(D+"/desi_gaussian_bao_ALL_GCcomb_cov.txt"); iCb=np.linalg.inv(Cb)
mu=np.array([.01041,.02223,.14208]); iCc=np.linalg.inv(1e-9*np.array([[.006621,.12444,-1.1929],[.12444,21.344,-94.001],[-1.1929,-94.001,1488.4]]))
c=299792.458; wg=2.4728e-5; wnu1=wg*7/8*(4/11)**(4/3)*3.044/3      # photons; one massless neutrino species
lnz=np.concatenate([np.linspace(0,np.log(12),4001)[:-1],np.linspace(np.log(12),np.log(1e9),6001)]); Z=np.exp(lnz)-1; A=1/(1+Z)
# one neutrino of 0.06 eV, the other two massless
q=np.linspace(1e-3,30,1500); Tn=1.9525*8.617333e-5; F0=np.trapezoid(q**3/(np.exp(q)+1),q)
fnu=np.array([np.trapezoid(q**2*np.sqrt(q**2+(.06*a/Tn)**2)/(np.exp(q)+1),q) for a in A])/F0
psi=lambda z:0.015*(1+z)**2.7/(1+((1+z)/2.9)**5.6)
def shape(kind,E2prev,p):
    if kind=="constant": return np.ones_like(Z)
    if kind=="w0wa": return A**(-3*(1+p[0]+p[1]))*np.exp(-3*p[1]*(1-A))
    rate={"with stars":psi(Z)*(1+Z)**3*(Z<20),"steady in time":np.ones_like(Z)}[kind.split("+")[0]]
    y=cumulative_trapezoid(rate/np.sqrt(E2prev),lnz,initial=0); f=(y[-1]-y)/y[-1]
    return f
def model(kind,H0,wb,wbc,p):
    h=H0/100; rad=(wg+2*wnu1)*(1+Z)**4+wnu1*fnu*(1+Z)**4; mat=wbc*(1+Z)**3
    wX=h*h-(rad[0]+mat[0]); f=np.ones_like(Z)
    for _ in range(1 if kind in("constant","w0wa") else 12):
        f=shape(kind,(rad+mat+wX*f),p)
    if kind.endswith("+early"): f=p[0]*f+(1-p[0])
    H=100*np.sqrt(rad+mat+wX*f); DM=cumulative_trapezoid(c/H*(1+Z),lnz,initial=0)
    g1=.0783*wb**-.238/(1+39.5*wb**.763); g2=.560/(1+21.1*wb**1.81); zs=1048*(1+.00124*wb**-.738)*(1+g1*(wbc)**g2)
    R=3*wb/(4*wg)*A; cs=c/np.sqrt(3*(1+R)); y=cs/H*(1+Z); tot=cumulative_trapezoid(y,lnz,initial=0)
    tail=(cs[-1]/H[-1])*(1+Z[-1]); rs=tot[-1]+tail-np.interp(np.log(1+zs),lnz,tot)
    th=rs/np.interp(np.log(1+zs),lnz,DM)
    rd=147.05*(wb/.02236)**-.13*(wbc/.1432)**-.23*(3.044/3.04)**-.1
    return f,H,DM,rd,th
def pred(H,DM,rd,z,k):
    m=np.interp(np.log(1+z),lnz,DM); dh=c/np.interp(np.log(1+z),lnz,H)
    return {"DM_over_rs":m,"DH_over_rs":dh,"DV_over_rs":(z*m*m*dh)**(1/3)}[k]/rd
def chi2(x,kind,parts=False):
    H0,wb,wbc,*p=x
    if not(50<H0<90 and .018<wb<.027 and .1<wbc<.2): return 1e9
    if kind.endswith("+early") and not 0<=p[0]<=1: return 1e9
    f,H,DM,rd,th=model(kind,H0,wb,wbc,p); r=np.array([pred(H,DM,rd,z,k) for z,k in zip(zb,qb)])-vb
    d=np.array([th,wb,wbc])-mu; a,b=r@iCb@r,d@iCc@d
    return (a,b) if parts else a+b
def fit(kind,p0=()):
    best=None
    for H0 in (66,69):
        x0=[H0,.0223,.1421,*p0]; s=minimize(chi2,x0,args=(kind,),method="Nelder-Mead",options=dict(maxiter=6000,xatol=1e-7,fatol=1e-5,initial_simplex=np.array([x0]+[[v+(d if i==j else 0) for j,v in enumerate(x0)] for i,d in enumerate([1.5,2e-4,1e-3]+[.15]*len(p0))])))
        s=minimize(chi2,s.x,args=(kind,),method="Nelder-Mead",options=dict(maxiter=6000,xatol=1e-7,fatol=1e-6))
        if best is None or s.fun<best.fun: best=s
    return best
if __name__=="__main__":
    res={}
    for kind,p0 in (("constant",()),("with stars",()),("steady in time",()),("w0wa",(-.5,-1.5))):
        s=fit(kind,p0); res[kind]=s; a,b=chi2(s.x,kind,True); H0,wb,wbc=s.x[:3]
        print("%-15s chi2=%.2f (BAO %.2f, CMB %.2f)  diff from constant %+.2f  H0=%.2f  Om=%.4f %s"%(kind,s.fun,a,b,s.fun-res["constant"].fun,H0,(wbc+.00064)/(H0/100)**2,np.round(s.x[3:],2)))
    # share of today's dark energy that may have been made at a steady pace while the rest was made early
    base=res["constant"].fun; print("share made at a steady pace, the rest early:")
    for e in (0,.02,.05,.1,.15,.2,.3,.5,1):
        g=lambda y:chi2([*y,e],"steady in time+early"); s=minimize(g,res["constant"].x if e<.3 else res["steady in time"].x,method="Nelder-Mead",options=dict(maxiter=4000,xatol=1e-7,fatol=1e-5)); s=minimize(g,s.x,method="Nelder-Mead",options=dict(maxiter=4000,xatol=1e-7,fatol=1e-6))
        print("   %.2f  chi2 - constant = %+.2f"%(e,s.fun-base))
