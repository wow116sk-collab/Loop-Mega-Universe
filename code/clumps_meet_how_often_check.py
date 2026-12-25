#!/usr/bin/env python3
"""How often do loose clumps of psi meet, and what happens first (topic 84)?  Clumps, knocks and gathering times as in topics 81 and 82.
Part 1  a small clump inside a big halo: passes, blows from the halo's own grains.   Part 2  a clump alone between halos in the widening zone: chance to be swallowed by something twice as heavy, later push off (field A, m = 0.803 H0, floor zero).
Part 3  the still U0: how thin a patch may be if its clumps are to meet in time; the thin pile that ten zones leave.   Part 4  how many stuck balls (topic 82) make one past the limit, with what flies off.
Sources: number of small clumps in a halo: Springel et al. 2008 (Aquarius); blows from the halo: Zeng et al. 2022; swallowing: Lacey & Cole 1993; clumping of the first ripples: Eisenstein & Hu 1998, Planck 2018;
growth beside a smooth part: V3.35 Part III, Hu, Barkana & Gruzinov 2000; collapse time 150/C: Essig et al. 2019. Rough by factors of a few. Needs numpy and scipy."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import erfc
G=6.674e-11;c=2.998e8;Ms=1.989e30;pc=3.0857e16;yr=3.156e7;GeV=1.783e-27;hc=1.9733e-16;mg=5.03;m=mg*GeV;ly=9.4607e15
L=(3e-9,1e-6,1e-4,1e-3,1e-2)
sig=lambda l:l*l/(8*np.pi*mg**2)*hc**2/m
def clump(M,rho=.02*Ms/pc**3):
    Mc=.1*M*Ms;r=(3*Mc/4/np.pi/rho)**(1/3);return rho,r,np.sqrt(G*Mc/r/3)
def tk(M,l,rho=.02*Ms/pc**3):
    rho,r,v=clump(M,rho);return 200/(sig(l)*rho*r)/np.sqrt(4*np.pi*G*rho)/yr
print('gathering time, years, for lam '+', '.join(f'{l:.0e}' for l in L))
for M in (1e4,1e5,1e6,1e9,1e12): print(f'   {M:.0e} Suns: '+' | '.join(f'{tk(M,l):.0e}' for l in L))
print('1. SMALL CLUMP IN A BIG HALO (Milky Way: 0.4 GeV/cm3 near the Sun, measured 0.3 to 0.5; meeting speed 300 km/s)')
rh=.4*GeV*1e6;vr=3e5
for M in (1e4,1e5,1e6,1e8):
    rho,r,v=clump(M);R=3*r;ve=np.sqrt(12)*v
    a0,m0,V=3.26e-5,2.52e7,4/3*np.pi*(433e3*pc)**3;n=a0*m0/.9*((M/m0)**-.9-(2*M/m0)**-.9)/V       # clumps between M and 2M
    tp=1/(n*np.pi*(2*R)**2*vr)/yr
    dE=(v/vr)**2*4                                                                              # share of its own energy taken up in one pass through an equal clump, order of magnitude
    s=1.55e5;slow=(ve/2/s)**3*4/(3*np.sqrt(np.pi));tm=1/(n*np.pi*(2*R)**2*ve*slow)/yr           # pairs slower than the speed that holds a clump
    q=[1/(rh*vr*sig(l))/yr for l in (L[0],L[-1])]
    print(f'   {M:.0e} Suns (holds its grains with {ve/1e3:.2g} km/s): passes through an equal one every {tp:.0e} yr; shaken apart by such passes after ~{tp/dE:.0e} yr; meets one slowly enough to join every ~{tm:.0e} yr; blown apart by the halo\'s own grains in {q[0]:.0e} (lam 3e-09) to {q[1]:.0e} yr (lam 1e-02) = {q[0]/tk(M,L[0]):.0e} of its gathering time')
print('   halo density below which a clump gathers before it is blown apart, in units of the density near the Sun: '+' | '.join(f'{M:.0e}: {3*clump(M)[2]*clump(M)[0]/(200*vr)/rh:.0e}' for M in (1e4,1e6,1e9,1e11)))
print('2. ALONE IN THE WIDENING ZONE')
h=.674;Om=.315;Ob=.0493;ns=.965;s8=.811;Or=9.2e-5
def T(k):                                                                                       # Eisenstein & Hu 1998, no wiggles; k in h/Mpc
    om=Om*h*h;ob=Ob*h*h;s=44.5*np.log(9.83/om)/np.sqrt(1+10*ob**.75);al=1-.328*np.log(431*om)*Ob/Om+.38*np.log(22.3*om)*(Ob/Om)**2
    g=Om*h*(al+(1-al)/(1+(.43*k*h*s)**4));q=k*(2.7255/2.7)**2/g;L0=np.log(2*np.e+1.8*q);return L0/(L0+(14.2+731/(1+62.5*q))*q*q)
lk=np.linspace(np.log(1e-5),np.log(1e6),60000);k=np.exp(lk);P=k**ns*T(k)**2
W=lambda x:np.where(x<1e-2,1-x*x/10,3*(np.sin(x)-x*np.cos(x))/np.maximum(x,1e-30)**3)
var=lambda R:np.trapezoid(P*k**3*W(k*R)**2,lk)
A8=s8**2/var(8.);Rm=lambda M:(3*M*h/(4*np.pi*2.775e11*Om))**(1/3)
S=lambda M:A8*var(Rm(M));print('   ripple size today at '+', '.join(f'{M:.0e} Suns: {np.sqrt(S(M)):.2f}' for M in (1e4,1e6,1e9,1e12)))
mA=.803
def rhs(t,y):
    a,f,u,D,Dp=y;H=np.sqrt(Om/a**3+Or/a**4+(u*u/2+mA*mA*f*f/2)/3);return [a*H,u,-3*H*u-mA*mA*f,Dp,-2*H*Dp+1.5*Om/a**3*D]
def go(fi,tend,**kw):
    a=1e-3;t=2/3*a**1.5/np.sqrt(Om);return solve_ivp(rhs,(t,tend),[a,fi,0,a,a*np.sqrt(Om/a**3)],rtol=1e-8,atol=1e-10,method='DOP853',**kw)
def H1(fi):
    e=lambda t,y:y[0]-1
    e.terminal=True
    s=go(fi,5,events=e);a,f,u=s.y[:3,-1];return np.sqrt(Om+Or+(u*u/2+mA*mA*f*f/2)/3)-1,s.t[-1],s.y[3,-1]
lo,hi=1.5,4.
for _ in range(40):
    mi=(lo+hi)/2
    if H1(mi)[0]>0: hi=mi
    else: lo=mi
_,t0,D0=H1(mi);sol=go(mi,400.,dense_output=True);H0=67.4e3/3.0857e22;un=1/H0/yr
a,f,u,D,_x=sol.y[:,-1];x=(u*u/2+mA*mA*f*f/2)/3/(Om/a**3);fc=1/(1+x);p=(-1+np.sqrt(1+24*fc))/4
print(f'   field at the start {mi:.2f} M_P, age now {t0*un/1e9:.1f} billion yr; far ahead the field weighs {x:.0f} times the matter and stays smooth, so clumping grows as size^{p:.3f}')
def grow(t):                                                                                    # t: years from now
    t=t/un+t0
    if t<=400: return sol.sol(t)[3]/D0
    return D/D0*(t/400)**(2/3*p)
print('   clumping against today after '+' | '.join(f'{t:.0e} yr: {grow(t):.2f}' for t in (1e10,3e10,1e11,1e12,1e24,1e30,1e37)))
def eaten(M,M2,g):                                                                              # Lacey & Cole 1993, eq. 2.26
    S1,S2,w1=S(M),S(M2),1.686;w2=w1/g;d=np.sqrt(2*S1*S2*(S1-S2))
    return .5*(w1-2*w2)/w1*np.exp(2*w2*(w1-w2)/S1)*erfc((S2*(w1-2*w2)+S1*w2)/d)+.5*erfc((S1*w2-S2*w1)/d)
for M in (1e4,1e5,1e6): print(f'   {M:.0e} Suns, chance to end in something over twice / over a thousand times its mass by '+' | '.join(f'{t:.0e} yr: {eaten(M,2*M,grow(t)):.2f} / {eaten(M,1e3*M,grow(t)):.2f}' for t in (1e10,1e11,1e24,1e30,1e37)))
gL=2.5*Om*quad(lambda a:(a*np.sqrt(Om/a**3+1-Om))**-3,0,1)[0]                                   # growth today over a, with a push that never ends
gend=quad(lambda a:(a*np.sqrt(Om/a**3+1-Om))**-3,0,np.inf)[0]*np.sqrt(1-Om)*2.5*Om/gL
print(f'   beside it, a push that never ends (cosmological constant): clumping stops at {gend:.2f} times today, and a clump of 1e6 Suns is eaten (over twice its mass) with chance {eaten(1e6,2e6,gend):.2f}, ever')
print('3. THE STILL U0')
tf=lambda rho:np.sqrt(3*np.pi/32/G/rho)/yr
r0=.315*1.878e-26*.674**2
for t in (1e22,1e24,1e30,1e37): print(f'   clumps in a patch meet within {t:.0e} yr if its mean density is over {3*np.pi/32/G/(t*yr)**2:.0e} kg/m3 = {3*np.pi/32/G/(t*yr)**2/r0:.0e} of the mean of matter today')
R=1.4e17*ly;v=1e6;M=v*v*R/G;rho=M/(4/3*np.pi*R**3);print(f'   what ten zones leave (V3.35, table A, step 2): {M/Ms:.0e} Suns, {rho:.0e} kg/m3, falls in within {tf(rho):.0e} yr')
ro=8*rho;ra=R/2;print('   if that pile were spread smooth, its own gathering time after the fall: '+' | '.join(f'lam {l:.0e}: {200/(sig(l)*ro*ra)/np.sqrt(4*np.pi*G*ro)/yr:.0e} yr' for l in L)+'  (psi lives ~1e41 yr if the second order of gravity breaks its count)')
print('   a clump left in that pile is blown apart by its thin grains in '+' | '.join(f'lam {l:.0e}: {1/(ro*v*sig(l))/yr:.0e} yr' for l in L))
print('4. HOW MANY STUCK BALLS IT TAKES (all of one size; none lost: 1/x; worst case, all freed energy pushed out with matter that just escapes: E = -G M^2/2R kept, so masses add as squares: 1/x^2;\n   by the runs of merger_spray_check.py: masses add as powers 1.48 (two equal, circling: 0.799 kept) to 1.65 (one and a third: 0.822 kept): x^-1.48 to x^-1.65)')
Mmax=lambda l:.22*np.sqrt(l/4/np.pi)*1.2209e19**3/mg**2*GeV
for l in L:
    row=[]
    for M in (1e4,1e5,3e5,1e6):
        x=np.sqrt(1.5*M*Ms*clump(M)[2]**2/(.070*Mmax(l)*c*c));row.append(f'{M:.0e}: '+('not stuck' if x>=1 else f'x {x:.2f}, {int(1/x)+1} to {int(1/x/x)+1}, by the runs {int(x**-1.48)+1} to {int(x**-1.65)+1}'))
    print(f'   lam {l:.0e}: '+' | '.join(row))
