#!/usr/bin/env python3
"""The gap of topic 74: the quanta of the first field have to vanish at the burst, yet a new zone needs them again. Does nature remake a thing that dies, by pressing?   (author's method, 2026-12-25)
Pattern 1: in a neutron star squeezed hard enough electrons are thought to turn into kaons, which die in 1.2e-8 s when alone, and all of them settle into one state; the star then falls in (Kaplan & Nelson 1986; Brown, Lee & Rho 2007).
(In a shrinking universe, fermions pairing up and halting the fall: Alexander & Biswas 2009, another use of the same step.)
Pattern 2, done in the laboratory: cold fermionic atoms join two by two into molecules, which are bosons and settle into one state (Greiner, Regal & Jin 2003; Jochim et al. 2003; Zwierlein et al. 2003).
Scaled: a cold pile of the light dark carrier psi (5 GeV, topic 74) falls in. The heavy quantum Phi carries charge 2 and dies alone into two psi. Once two psi with opposite motion carry together what one Phi weighs, the death runs backwards, psi + psi -> Phi at rest,
and the filled sea keeps Phi from dying again. (One psi alone cannot turn into Phi: energy and motion do not both balance.) Phi in one state is what link C6 of V3.35 starts from. No ball has to last.
Part 1  the least pile.   Part 2  when pressing remakes Phi.   Part 3  fast enough? What that says about the burst, the tilt and r.
Part 4  fall, ceiling, flip and roll when only a share f of the energy is the field and the rest behaves like light (equations of cold_ball_and_flip.py with light added).
Part 5  how cold the pile must be, in one pure number.   Part 6  how long a pile takes to gather.   Units in parts 2 to 5: GeV, or M_P = 1."""
import sys,os,io,contextlib,numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cold_ball_and_flip import plateau as F,roll
with contextlib.redirect_stdout(io.StringIO()): import lmu_chain as L
MP,MPl=2.435e18,1.2209e19;GeVg=1.783e-24;Ms=1.98847e33;GeVs=6.582e-25;cm=1.9733e-14;rho_kg=2.32e20;md=5.03;g=106.75       # 1 GeV^4 = 2.32e20 kg/m3
_,V0,m_,H_,Tb,_=L.Nstar(1e13);m=m_*MP
print('1. THE LEAST PILE')
M=.384*MPl**3/md**2*GeVg;print(f'   cold psi of {md} GeV hold themselves up to .384 M_Pl^3/m^2 = {M:.1e} g = {M/Ms:.3f} Suns, radius {9.5*(.9396/md)**2:.2f} km (Oppenheimer & Volkoff 1939; for neutrons: 0.7 Suns, 9.5 km; dark stars of this kind: Kouvaris & Nielsen 2015)')
print(f'   as a hole seen from U0: {2.95*M/Ms*1e3:.0f} m in radius, lasting {2.1e67*(M/Ms)**3:.0e} years; the pile of 11.3 g of V3.35 lasts 1e-22 s')
print('2. PRESSING REMAKES THE HEAVY QUANTUM')
kF=m/2;rho1=kF**4/(4*np.pi**2);n1=kF**3/(3*np.pi**2);H1=np.sqrt(rho1/3)/MP
print(f'   Phi weighs {m:.2e} GeV. The sea of psi reaches half of that, one half from each, at {rho1*rho_kg:.1e} kg/m3: far above the hole\'s density when it closes ({1.8e19*(Ms/M)**2:.0e}), far below the plateau (1.1e84) and the ceiling (2.1e96). It happens inside, on the way down')
print(f'   the fall at that point: H = {H1:.1e} GeV, one e-fold in {GeVs/H1:.0e} s')
print('3. FAST ENOUGH?')
Nq=n1/H1**3;need=np.log(Nq);left=1/(2*H1)                                                                  # the sea falls like light: time left before the ceiling is 1/(2H)
G=lambda T:np.sqrt(np.pi**2*g/90)*T*T/MP;yy=lambda T:np.sqrt(8*np.pi*G(T)/m)                                  # rate of Phi -> psi psi, and the coupling y that gives it
print(f'   rate of Phi <-> psi psi: the same number that sets the heat of the burst, G = 3.42 T_b^2/M_P, if Phi dies mostly that way. Time left before the ceiling: 1/(2H) = {left*GeVs:.0e} s')
print(f'   at T_b = 1e11 GeV: {G(1e11)*left:.0e} steps in the time left: too slow')
Tc,Tm=[10**brentq(lambda x:G(10**x)*left-k,8,16) for k in (1,need)]
V0M=V0/MP**4 if V0>1 else V0;ym=(V0M*16*np.pi**2)**.25/np.sqrt(6);Tl=Tc*ym/yy(Tc)
print(f'   a) most of the sea turns over at all (1 step): T_b above {Tc:.1e} GeV, y = {yy(Tc):.4f}')
print(f'   b) one single state filled up from nothing (ln {Nq:.0e} = {need:.0f} steps): T_b above {Tm:.1e} GeV, y = {yy(Tm):.4f}')
print(f'   ceiling on y: psi weighs y sqrt6 M_P on the plateau, its quantum correction 4 (y sqrt6)^4/(64 pi^2) must stay below the height V0 = {V0M:.2e} M_P^4: y < {ym:.4f}, T_b < {Tl:.1e} GeV')
print(f'   so a) fits (room {ym/yy(Tc):.1f} times in y); b) misses by {yy(Tm)/ym:.1f} times in y, correction {(yy(Tm)/ym)**4:.0f} times V0; it fits with {(yy(Tm)/ym)**4:.0f} or more kinds of psi (rate goes as n y^2, correction as n y^4), or with partners that cancel the correction')
for T in (1e11,Tc,Tl,Tm): N,_,_,_,_,_=L.Nstar(T);n,rr=L.tilt(N);print(f'      T_b = {T:.1e} GeV: N = {N:.1f}, n_s = {n:.4f} ({(n-.9682)/.0032:+.1f} sigma), r = {rr:.4f}')
print('4. THE FALL WITH A SHARE f OF FIELD (share taken when H = -m/12), RUNS')
def flip(f,e,ph,m,rc):
    H0=m/12;rt=3*H0*H0;A=np.sqrt(2*f*rt)/m;R=(1-f)*rt;b=np.sqrt(max(0,1-e*e))
    x,y,vx,vy=A*np.cos(ph),b*A*np.sin(ph),-m*A*np.sin(ph),b*m*A*np.cos(ph);p=np.hypot(x,y)+1e-14;dp=(x*vx+y*vy)/p;J=2*F.K(p)*(x*vy-y*vx)/p**2
    ch=lambda p,n:J*J*np.exp(-6*n)/(4*max(F.K(p),1e-300)) if J else 0.
    tot=lambda p,dp,n:dp*dp/2+ch(p,n)+m*m*F.V(p)+R*np.exp(-4*n)
    rp=lambda p,dp,n:dp*dp+2*ch(p,n)+4/3*R*np.exp(-4*n)                                                     # rho + pressure
    ang=lambda p,n:J*J*np.exp(-6*n)/(4*F.K(p)**2)*F.dK(p) if J and abs(p)<200 else 0.
    def rhs(t,y): p,dp,n,H=y;return [dp,-3*H*dp+ang(p,n)-m*m*F.dV(p),H,-rp(p,dp,n)/2*(1-2*tot(p,dp,n)/rc)]
    ev=lambda t,y:y[3];ev.terminal=True;ev.direction=1;o=dict(rtol=1e-9,atol=[1e-13,1e-16,1e-11,1e-17],method='DOP853')
    q=solve_ivp(rhs,(0,1e3/m),[p,dp,0,-np.sqrt(tot(p,dp,0)/3)],events=ev,**o)
    if not len(q.t_events[0]): return None
    yb=q.y[:,-1];yb[3]=0.;q=solve_ivp(rhs,(0,50),yb,**o);y0=q.y[:3,-1];hub=lambda y:np.sqrt(tot(*y)/3)
    def r3(t,y): p,dp,n=y;return [dp,-3*hub(y)*dp+ang(p,n)-m*m*F.dV(p),hub(y)]
    ep=lambda y:rp(*y)/2/hub(y)**2;en=lambda t,y:1-ep(y);en.terminal=True;en.direction=1
    q=solve_ivp(r3,(0,1e4/m),y0,events=en,rtol=1e-9,atol=[1e-13,1e-17,1e-11],method='DOP853')
    if not len(q.t_events[0]): return abs(yb[0]),0.
    y1=q.y[:,-1];p1=abs(y1[0]);return abs(yb[0]),(y1[2]-yb[2]+max(0,roll(p1)) if p1>1 else 0.)
mm=m/MP;rc=.41*(8*np.pi)**2;best=None
for f in (1.,1e-1,1e-2,1e-3,1e-4,5e-5,3e-5,2e-5,1e-5,3e-6,1e-6):
    v=[flip(f,e,ph,mm,rc) for e in (0.,.9,1.) for ph in (.4,1.2,2.)];v=[a for a in v if a];n=np.array([a[1] for a in v]);p=np.array([a[0] for a in v])
    print(f'   f = {f:.0e}: field at the flip {p.min():.1f} to {p.max():.1f} M_P, e-folds after it {n.min():.1e} to {n.max():.1e}, runs with more than 81: {(n>81).sum()} of {len(n)}')
    if (n>81).all(): best=f                                                                  # smallest share at which all nine runs work
print(f'   every run works down to f = {best:.0e}')
back=np.sqrt((mm/12)/(H1/MP));print(f'   between remaking and H = m/12 the share falls {back:.0f} times (cold matter against light), so at the remaking at least {best*back:.1e} of the energy has to go over')
print('5. HOW COLD: ENTROPY PER DARK GRAIN, sigma')
T=(3*(mm/12)**2*30/np.pi**2/g)**.25*MP;s=2*np.pi**2/45*g*T**3;share=lambda sg:m/2*max(0,s/sg-5/6*m*T*T)/(3*(m/12)**2*MP**2)
sm=10**brentq(lambda x:share(10**x)-best,0,9);print(f'   a warm pile puts what does not fit into its heat into one state once its charge is above ~5 m T^2/6 (after Haber & Weldon 1981). Share at H = m/12 (T = {T:.1e} GeV) is enough if sigma < {sm:.0f}, given time to settle')
lam=np.sqrt(2*np.pi)*cm/(md*1e-3);nd=.4/md;print(f'   dark matter near the Sun as grains of 5 GeV: sigma = {2.5+np.log(2/(nd*lam**3)):.0f}: cold enough. Hot start of our own zone: {7.04/6.13e-10:.1e}: not. A pile of light alone: no grains at all, never')
print('6. GATHERING BY GRAVITY ALONE (two-body), a clump without a hole in it')
for Mc,tc in ((1e6,1e8),(1e9,1e8)): N=Mc*Ms/(md*GeVg);print(f'   {Mc:.0e} Suns: {N:.0e} grains, core falls in after ~{16*.14*N/np.log(.4*N)*tc:.0e} years. Grains that touch one another do it far sooner (Balberg & Shapiro 2002)')
rs,v,sm_=.02*Ms/(3.0857e18)**3,5e6,1.;tr=1/(rs*sm_*v)/3.156e7;print(f'   grains that touch at 1 cm2/g (about the most that clusters allow) in a small galaxy (.02 Suns/pc3, 50 km/s): one meeting per {tr:.0e} years, core falls in after ~290 of them, {290*tr:.0e} years')
print('7. WHAT KEEPS psi ALIVE THAT LONG');t6=MPl**4/md**5*GeVs/3.156e7;print(f'   if gravity breaks the count at the first order that it can for a proton-like grain, life ~ M_Pl^4/m^5 = {t6:.0e} years: shorter than the gathering by gravity alone, longer than by touching. A count tied to a force of its own is not broken')
print('8. TWO OTHER PATTERNS')
print('   swinging in step (a field that burns only while it is dense, quanta that never die alone): resonance stops when the swing is small and leaves a fair part of the energy unburnt (Kofman, Linde & Starobinsky 1997), allowed is 1 in 1.7e20 (topic 73): fails')
print('   a knot that cannot come undone (magnetic pole; pressed or hit it swells into a zone: Borde, Trodden & Vachaspati 1999; Sakai et al. 2006): needs a field with a ring of floors, V = V0 (1 - phi^2/v^2)^2, in place of the plateau. On the sky:')
def dw(v,N):
    e=lambda p:.5*(4*p/v**2/(1-p*p/v**2))**2
    pe_=brentq(lambda p:e(p)-1,1e-6*v,v*(1-1e-9));dN=lambda p:(v*v/4)*np.log(pe_/p)-(pe_**2-p**2)/8
    p=np.exp(brentq(lambda l:dN(np.exp(l))-N,np.log(pe_)-1-8*N/v**2*1.5-20,np.log(pe_)));V=lambda p:(1-p*p/v**2)**2;d=1e-3*v
    et=-4/v**2*(1-3*p*p/v**2)/(1-p*p/v**2)**2;return 1-6*e(p)+2*et,16*e(p)
for v in (10,14,18,22,30):
    a=[dw(v,N) for N in (50,60)];print(f'      v = {v} M_P: n_s = {a[0][0]:.4f} to {a[1][0]:.4f}, r = {a[0][1]:.3f} to {a[1][1]:.3f}')
ok=max((dw(v,N)[0],v,N,dw(v,N)[1]) for v in np.arange(8,40,.5) for N in (50,55,60) if dw(v,N)[1]<.034);print(f'      with r < .034 as measured the best is v = {ok[1]} M_P, N = {ok[2]}: n_s = {ok[0]:.4f}, {(ok[0]-.9682)/.0032:+.1f} sigma')
