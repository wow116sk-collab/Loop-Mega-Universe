#!/usr/bin/env python3
"""Two links of the chain, computed and not quoted. Units: reduced Planck mass M_P = 1, hbar = c = 1.
(1) the greatest mass of a cold ball, one quantum state of the plateau field, that can still hold itself up;
(2) what the field does when such stuff falls in: from cold matter, through the ceiling, onto the plateau. How many e-folds follow, and how often.
Field: complex, on the plateau V = V0 tanh^2(phi/sqrt6) (alpha-attractor T-model with alpha = 1: Kallosh & Linde 2013; Carrasco, Kallosh & Linde 2015).
Its phase is free, so its charge is kept (Coleman 1985). Kinetic term: phi'^2/2 + K(phi) theta'^2, K = (3/4) sinh^2(2 phi/sqrt6), which is phi^2/2 for small phi."""
import numpy as np
from scipy.integrate import solve_ivp
s6=np.sqrt(6)
class free:                                     # check case: a free field, Kaup 1968
    V=staticmethod(lambda p:p*p/2);dV=staticmethod(lambda p:p);K=staticmethod(lambda p:p*p/2);dK=staticmethod(lambda p:p)
class plateau:                                  # m = 1, so V0 = 3 m^2
    V=staticmethod(lambda p:3*np.tanh(p/s6)**2);dV=staticmethod(lambda p:s6*np.tanh(p/s6)/np.cosh(p/s6)**2)
    K=staticmethod(lambda p:.75*np.sinh(2*p/s6)**2);dK=staticmethod(lambda p:.75*4/s6*np.sinh(2*p/s6)*np.cosh(2*p/s6))
def star(f,p0):
    """mass of the ball with central field p0 (in M_P^2/m): Einstein-Klein-Gordon in a static round space, frequency found by bisection"""
    def rhs(r,y,w2):
        p,q,M,s=y;N=1-M/(4*np.pi*r);a=w2/(N*s*s);kin=f.K(p)*a;rho=N*q*q/2+kin+f.V(p);S=N*q*q+2*kin
        ds=s*r*S/(2*N);dM=4*np.pi*r*r*rho;dN=-dM/(4*np.pi*r)+M/(4*np.pi*r*r)
        return [q,(f.dV(p)-f.dK(p)*a)/N-q*(2/r+ds/s+dN/N),dM,ds]
    lo,hi=.2,9.;e1=lambda r,y,w2:y[0];e2=lambda r,y,w2:y[1]-1e-12;e1.terminal=e2.terminal=True;e2.direction=1
    for _ in range(66):
        w2=(lo+hi)/2;r=solve_ivp(rhs,(1e-4,80),[p0,-1e-9,0,1],args=(w2,),events=(e1,e2),rtol=1e-9,atol=1e-12,method='DOP853')
        if len(r.t_events[0]): hi=w2
        else: lo=w2
        if hi-lo<1e-13: break
    k=np.argmin(np.abs(r.y[0]));M=r.y[2][k];R=np.interp(.99*M,r.y[2],r.t);return M,R
def flip(e,ph,m,rc,Hs=-1/12.,full=False):
    """fall and flip in even space with the ceiling rc (effective equations: Ashtekar, Pawlowski & Singh 2006). e = 1: motion through the middle; e = 0: round orbit."""
    f=plateau;H0=Hs*m;rho=3*H0*H0;A=np.sqrt(2*rho)/m                                    # start as cold matter, H = -m/12
    x,y=A*np.cos(ph),np.sqrt(max(0,1-e*e))*A*np.sin(ph);vx,vy=-m*A*np.sin(ph),np.sqrt(max(0,1-e*e))*m*A*np.cos(ph)
    p=np.hypot(x,y)+1e-12;dp=(x*vx+y*vy)/p;J=2*f.K(p)*(x*vy-y*vx)/p**2                  # J a^3: the charge
    rho=lambda p,dp,n:dp*dp/2+J*J*np.exp(-6*n)/(4*max(f.K(p),1e-300))*(J!=0)+m*m*f.V(p)
    h=-np.sqrt(rho(p,dp,0)/3)
    def rhs(t,y):
        p,dp,n,H=y;ang=(J*J*np.exp(-6*n)/(4*f.K(p)**2)*f.dK(p)) if J else 0.
        r=rho(p,dp,n);kin2=dp*dp+(J*J*np.exp(-6*n)/(2*f.K(p)) if J else 0)
        return [dp,-3*H*dp+ang-m*m*f.dV(p),H,-kin2/2*(1-2*r/rc)]
    b=lambda t,y:y[3];b.terminal=True;b.direction=1
    r=solve_ivp(rhs,(0,1e3/m),[p,dp,0,h],events=b,rtol=1e-10,atol=[1e-12,1e-14,1e-12,1e-16],method='DOP853')
    if not len(r.t_events[0]): return None
    yb=r.y[:,-1];yb[3]=0.
    # after the flip: past the ceiling's own push with the full equations; from then on H comes from the Friedmann constraint
    q=solve_ivp(rhs,(0,50),yb,rtol=1e-10,atol=[1e-12,1e-14,1e-12,1e-16],method='DOP853');y0=q.y[:3,-1]
    hub=lambda y:np.sqrt(max(rho(y[0],y[1],y[2]),0)/3)
    def r3(t,y):
        p,dp,n=y;H=hub(y);x=J*J*np.exp(-6*n);k=f.K(p) if abs(p)<200 else 1e300;return [dp,-3*H*dp+(x/(4*k*k)*f.dK(p) if x>1e-250 and abs(p)<200 else 0.)-m*m*f.dV(p),H]
    ep=lambda y:(y[1]**2+J*J*np.exp(-6*y[2])/(2*f.K(y[0])))/2/hub(y)**2
    en=lambda t,y:1-ep(y);en.terminal=True;en.direction=1
    q=solve_ivp(r3,(0,1e4/m),y0,events=en,rtol=1e-10,atol=[1e-12,1e-16,1e-12],method='DOP853')
    if not len(q.t_events[0]): return abs(yb[0]),yb[2],0.,abs(q.y[0]).max(),0.
    y1=q.y[:,-1];q=solve_ivp(r3,(0,4/hub(y1)),y1,rtol=1e-9,atol=[1e-12,1e-16,1e-12],method='DOP853');y2=q.y[:,-1];n=y2[2]-yb[2]
    if ep(y2)>1 or roll(abs(y2[0]))<1: return abs(yb[0]),yb[2],n,abs(y2[0]),0.
    if full:                                                                                   # follow the roll to its end
        ed=lambda t,y:1-ep(y);ed.terminal=True;ed.direction=-1
        q=solve_ivp(r3,(0,1e9/m),y2,events=ed,rtol=1e-9,atol=[1e-12,1e-18,1e-10],method='LSODA');return abs(yb[0]),yb[2],n+q.y[2,-1]-y2[2],abs(y2[0]),roll(abs(y2[0]))
    return abs(yb[0]),yb[2],n+roll(abs(y2[0])),abs(y2[0]),roll(abs(y2[0]))
pe=s6/2*np.arcsinh(2/np.sqrt(3))                                                               # end of the roll: V'/V = sqrt2
roll=lambda p:.75*(np.cosh(2*p/s6)-np.cosh(2*pe/s6))                                           # e-folds left at field p, slow roll
if __name__=='__main__':
    print('1. cold ball: greatest mass in units of M_Pl^2/m (M_Pl = 1.221e19 GeV)')
    for nm,f,P in (('free field (known answer 0.633, Kaup 1968)',free,np.linspace(.30,.50,9)),('plateau field',plateau,np.linspace(.20,.60,17))):
        v=[(star(f,p),p) for p in P];k=int(np.argmax([a[0][0] for a in v]));(M,R),p=v[k]
        print(f'   {nm}: {M/(8*np.pi):.3f} at central field {p:.2f} M_P; radius (99% of the mass) {R:.1f}/m; radius over its own horizon radius {R/(M/(4*np.pi)):.2f}')
    print('2. the flip: field starts as cold matter falling together (H = -m/12), ceiling 0.41 Planck density = 259 M_P^4, m = 6.3e-6 M_P')
    m=6.3e-6;rc=.41*(8*np.pi)**2;rng=np.random.default_rng(1);res=[]
    g=flip(.9,.7,m,2e-8,full=True);print(f'   check of the roll formula with a low ceiling (2e-8 M_P^4), followed to the end: {g[2]:.0f} e-folds in all, formula gives {g[4]:.0f} for the roll')
    for e in (0.,.5,.9,.99,1.):
        row=np.array([g for g in (flip(e,ph,m,rc) for ph in (np.arange(8)+.5)/8*np.pi) if g]);res.append(row)
        print(f'   orbit e = {e}: {len(row)} runs; {-row[:,1].mean():.1f} e-folds of falling; field at the flip {row[:,0].min():.1f} to {row[:,0].max():.1f} M_P; where the roll starts {row[:,3].min():.1f} to {row[:,3].max():.1f} M_P; e-folds after the flip {row[:,2].min():.2g} to {row[:,2].max():.2g}',flush=True)
    a=np.vstack(res);print(f'   all {len(a)} runs: share with more than the 81 e-folds that the first light asks for: {(a[:,2]>81).mean():.2f}')
    print(f'   quantum jumps beat the roll above {56/np.sqrt(2.1e-9):.1e} e-folds; the runs start at {a[:,2].min():.1e} to {a[:,2].max():.1e}')
    V0=3*m*m;print('   how high the ceiling has to be (in units of the density of the plateau), and what it gives:')
    for x in (3,10,30,100,1e3,1e4,1e6,1e8,rc/V0): g=flip(.9,.7,m,x*V0);print(f'      {x:.3g}: {g[2]:.3g} e-folds')
