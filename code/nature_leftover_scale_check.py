#!/usr/bin/env python3
"""Look for something in nature that burns and leaves a rest, change the scale, and see whether it fills the gap 'why did a part of the first field not catch fire?'   (author's method, 2026-12-25)
Part 1  two leftovers in nature.   Part 2  the first one scaled: heavy quanta that burn by meeting.   Part 3  the second one scaled: heavy quanta that die alone and hand their count on.
Part 4  what the second one costs: cold balls made of the same quanta.   Part 5  a third thing in nature, the neutron that is safe inside a nucleus, scaled to a ball.       Numbers of the chain as in unlit_part_dark_matter_check.py."""
import sys,os,numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cold_ball_and_flip import plateau,free
MP=2.435e18;MPl=1.2209e19;GeVs=6.582e-25;GeVg=1.783e-24;yr=3.156e7
m,Tb,g=1.63e13,1e11,106.75;rb=np.pi**2/30*g*Tb**4;H=np.sqrt(rb/3)/MP;need=1/1.7e20;R=.1200/.02237;eta=273.9e-10*.02237
print('1. NATURE')
print(f'   A. matter against antimatter, burning by meeting: a start with equal parts would leave ~1e-18 per photon (Steigman & Scherrer 2018: 5e-19); measured {eta:.1e}. So what is left is a surplus, not bad burning')
print(f'   B. neutron -> proton: the heavier carrier dies alone in ~880 s and hands its count to the lightest carrier, which stays (proton: more than 2.4e34 years)')
print('2. A SCALED TO THE FIRST FIELD: quanta of 1.63e13 GeV that can burn only by meeting')
print(f'   expansion at the burst H = {H:.1e} GeV; wanted rest: 1 part in {1/need:.1e}')
f=lambda v,M=m:H*M**3*v/(4*np.pi*rb)
for v in (1e-1,1e-3,1e-6): print(f'   best burning that quantum rules allow, 4 pi/(m^2 v), at v = {v:.0e} c: rest 1 part in {1/f(v):.1e}, i.e. {f(v)/need:.0e} times too much')
print(f'   to burn well enough they would have to move at {need*4*np.pi*rb/(H*m**3):.0e} c. Heaviest grain in heat that can burn by meeting: ~194 TeV (Smirnov & Beacom 2019, after Griest & Kamionkowski 1990): {m/1.94e5:.0e} times lighter')
print('   (loose quanta; one field swinging in step can burn faster and is not covered by this limit)')
print('3. B SCALED: the heavy quantum dies alone and hands its count to the lightest dark carrier')
print(f'   it lives about 1/H at the burst: {GeVs/H:.0e} s, against 880 s for the neutron: {880/(GeVs/H):.0e} times faster')
md=R*.9383;nphi=rb/m;s=2*np.pi**2/45*g*Tb**3;s0=2*np.pi**2/45*3.91*(2.7255*8.617e-14)**3;nb=.02237*1.0538e-5*(1.973e-14)**3/.9383/s0*s
print(f'   if ordinary and dark matter got the same surplus, one for one, the dark grain weighs {md:.1f} GeV (Kaplan, Luty & Zurek 2009: 5 to 15 GeV) and the surplus is 1 per {nphi/nb:.1e} quanta of the field')
print(f'   then one number, the surplus, stands for both amounts; what is paid for it is the weight of the grain. Dark pairs have to burn off by meeting: allowed, {md:.0f} GeV is far below 194 TeV')
k=.056;c=lambda M:k*M*M/(4*np.pi*MP)/(.8*2.133e-42*.6736);print(f'   feed-back on field A: {c(md):.0e} times too heavy instead of {c(m):.0e}: better, not cured')
print('4. THE COST')
Rm=8.5;Q=3.3e11;rate=m*4*np.pi*Rm**2/(192*np.pi**2);print(f'   a cold ball of {Q:.1e} such quanta, {Rm} Compton lengths in radius, can lose them through its skin at most at omega^3/(192 pi^2) per area (Cohen, Coleman, Georgi & Manohar 1986): gone in {Q/rate*GeVs:.0e} s')
print(f'   the chain (C4) lets one ball wait {2e55:.0e} years for a partner. So the same quanta cannot both die alone at the burst and last in balls')
print(f'   a ball of the light carrier instead, if it is a boson: greatest mass .633 M_Pl^2/m = {.633*MPl**2/md*GeVg/1e3:.0e} kg instead of 9.4 g')
print('5. C. THE NEUTRON IN A NUCLEUS: alone it dies, bound it lasts, because the binding shuts the door. Same for quanta in a ball?')
def omega(f,p0):                                 # star() of cold_ball_and_flip.py, returning mass (M_Pl^2/m) and energy per quantum omega/m seen from far away
    def rhs(r,y,w2):
        p,q,M,s=y;N=1-M/(4*np.pi*r);a=w2/(N*s*s);kin=f.K(p)*a;rho=N*q*q/2+kin+f.V(p);S=N*q*q+2*kin
        ds=s*r*S/(2*N);dM=4*np.pi*r*r*rho;dN=-dM/(4*np.pi*r)+M/(4*np.pi*r*r);return [q,(f.dV(p)-f.dK(p)*a)/N-q*(2/r+ds/s+dN/N),dM,ds]
    lo,hi=.2,9.;e1=lambda r,y,w2:y[0];e2=lambda r,y,w2:y[1]-1e-12;e1.terminal=e2.terminal=True;e2.direction=1
    for _ in range(66):
        w=(lo+hi)/2;r=solve_ivp(rhs,(1e-4,80),[p0,-1e-9,0,1],args=(w,),events=(e1,e2),rtol=1e-9,atol=1e-12,method='DOP853')
        if len(r.t_events[0]): hi=w
        else: lo=w
        if hi-lo<1e-13: break
    k=np.argmin(np.abs(r.y[0]));return r.y[2][k]/(8*np.pi),np.sqrt(w)/r.y[3][k]
M,w=omega(free,.38);print(f'   check, free field: mass {M:.3f}, energy per quantum {w:.3f} m (known: 0.633 and 0.853)')
for p0 in (.05,.12,.35):
    M,w=omega(plateau,p0);print(f'   plateau field, ball of {M:.2f} M_Pl^2/m ({M/.579:.2f} of the greatest): energy per quantum {w:.3f} m')
wm=w;print(f'   so a ball at its limit is safe only if the lightest carrier weighs more than {wm:.2f} m. Then a free quantum gives at most {100*(1-wm):.0f}% of its energy to light, and {100*wm:.0f}% stays in carriers as heavy as in part 2, which cannot burn off by meeting: {f(1e-3,wm*m)*wm/need:.0e} times too much dark matter at v = 1e-3 c')
