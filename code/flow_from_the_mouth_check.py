#!/usr/bin/env python3
"""Topic 88: what waits at the mouth of the hole goes on flowing in.  Can that make our zone speed up?  (author's picture, 25 December 2026: like spraying all the time)
Part 1  how much waits outside.   Part 2  how much has to come in, if matter that comes in everywhere is to speed the widening up (creation pressure p = -Gamma rho/3H: Prigogine et al. 1988; Lima et al.; inflow from outside: Tetradis 2003).
Part 3  how far the edge of our zone is, so whether anything that comes in there can have reached us.   Part 4  how round a trickle through an open hole is.
Part 5  the fountain at the bottom of a pit (author, the same evening): what is sprayed out falls back, what is far is held by its own weight.  Part 6  when parts that hold themselves back lag behind, does the average speed up?  (two pieces, after Rasanen 2006)
Values: H0 = 67.4 km/s/Mpc, matter 0.31, part that we see 46.1 billion light-years in radius; chain of V3.36 (lam 1e-4, clump of 1e6 Suns, N_tot 1e4 to 6e8).  numpy and scipy only, seconds."""
import numpy as np
from scipy.integrate import solve_ivp,quad
G,c,Ms,yr,ly,mp=6.6743e-11,2.99792458e8,1.98847e30,3.15576e7,9.4607e15,1.67262e-27
H0=67.4e3/3.0857e22;Om=.31;rc=3*H0**2/(8*np.pi*G);R=46.1e9*ly;V=4/3*np.pi*R**3;Mc=7.96e25;Mcl=1e6*Ms
print('1. WHAT WAITS OUTSIDE');print(f'   pile that fell in {Mc:.1e} kg; clump round it {Mcl:.1e} kg, {Mcl/Mc:.1e} times as much')
print('2. WHAT HAS TO COME IN')
print(f'   part that we see: matter {Om*rc*V:.1e} kg, what is called dark energy {(1-Om)*rc*V:.1e} kg = {(1-Om)*rc*V/Mcl:.0e} whole clumps')
# flat space with matter only, Gamma = g H: q = (1 - g)/2, so it speeds up only if g > 1; q0 = -0.53 needs g = 2.06
for nm,g in (('just not slowing down, q = 0',1.),('as measured, q = -0.535',2.07)):
    r=g*H0*rc;print(f'   {nm}: matter must grow at {g:.2f} H, {r*V:.1e} kg/s in all = {r*V/Ms:.1e} Suns a second = a whole clump every {Mcl/(r*V):.2f} s; per place: one proton in a cubic metre every {mp/r/yr/1e9:.1f} billion years')
# if it is added to the matter that we have, 0.31, at this moment
g=lambda q:1-2*q
f=lambda a,w:None
# history: rate Gamma rho = 3 H rho_c (1-Om): the same widening as with a constant push (Lima, Jesus & Oliveira 2010)
E=lambda a:np.sqrt(Om*a**-3+1-Om)
t=quad(lambda a:1/a/E(a),0,1)[0]/H0/yr/1e9
s=solve_ivp(lambda x,y:[3*(1-Om)*np.exp(3*x)],(np.log(1e-3),0),[Om+(1-Om)*1e-9],rtol=1e-10,atol=1e-14)
print(f'   steady inflow that copies the measured widening: age {t:.1f} billion years; matter in the same piece of space goes from {Om:.2f} to {s.y[0,-1]:.2f}, {s.y[0,-1]/Om:.1f} times as much; half of what came in, came after size {0.5**(1/3):.2f} of today')
print('3. HOW FAR IS THE EDGE')
Nk=52.3+np.log(.05*c/(H0*3.0857e22))                                                             # e-folds left when the Hubble length of today went out
for N in (81,1e4,6e8): print(f'   N_tot {N:.0e}: the edge lies at least 10^{(N-Nk)/np.log(10):.3g} Hubble lengths away; light has come {R*H0/c:.1f} since the burst')
et=quad(lambda a:1/a**2/E(a),1,np.inf)[0];print(f'   ever, if the push stayed constant: {et:.1f} more')
print('4. A TRICKLE THROUGH AN OPEN HOLE');p=np.array([-1/3,2/3,2/3]);H=p.mean();sh=np.sqrt(((p-H)**2).sum()/6)/H;print(f'   near the middle space stretches one way and closes two ways (Kasner {p.round(2)}): shear over mean rate {sh:.1f}; the first pile had to be round to 1 part in 6e14 as it closed')
print(f'   fall from the mouth to the middle takes at most {np.pi*G*Mc/c**3:.0e} s for this hole, {np.pi*G*Mcl/c**3:.0f} s if it has eaten its whole clump')
print('5. THE FOUNTAIN IN A PIT');x=np.array([1,2,5,20]);v=np.sqrt(1.1-1+1/x);print('   sprayed at 1.05 times the speed that just gets away: speed at 1, 2, 5, 20 times the mouth: '+', '.join(f'{a:.2f}' for a in v/v[0])+' of the first; seen in the sky: speed grows with distance, 1, 2, 5, 20')
print(f'   own weight alone: with the matter that we have (0.31 of what would just stop it) the widening never turns back; it would slow at q = {Om/2:+.2f}, measured {Om/2-(1-Om):+.2f}')
print(f'   a mouth that sprays is choked by what falls back at a pace of one e-fold in 4GM/c3 = {4*G*Mc/c**3:.0e} s for this hole')
print('6. TWO PIECES, NO PUSH (toy of Rasanen 2006): one empty, goes on at an even pace; one that slows, stops and falls back. Empty share 0.3 of the volume when the dense one is largest')
f=np.linspace(.3,6.,200001);t=f-np.sin(f);w=.3;a1=2*(w/(1-w))**(1/3)*t/np.pi;a2=1-np.cos(f);v1=a1**3/(a1**3+a2**3);v2=1-v1;H1,H2=1/t,np.sin(f)/a2**2
H=v1*H1+v2*H2;acc=-v2/a2**3+2*(v1*H1**2+v2*H2**2-H**2);q=-acc/H**2                                # exact: each piece has a'' <= 0; the second term is the spread of the rates (Buchert 2000)
j=np.where(q<0)[0][0];k=q.argmin();print(f'   every piece only slows; the average starts to speed up when the dense piece, falling back, is at {a2[j]/2:.2f} of its largest size (it is then {v2[j]:.2f} of the volume); strongest q = {q[k]:+.1f}; after it has gone the average slows no more and speeds up no more (q -> 0)')
