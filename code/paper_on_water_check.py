#!/usr/bin/env python3
"""The author's picture of 25 December 2026 (topic 81): scraps of paper on water, drops that make waves, the scraps gather loosely until the surface can no longer carry them, then they go down at once and what was in the pile flies out all round. And: psi need not live for ever, only long enough.
Part 1  do waves gather, or do the dents?   Part 2  how a loose clump tightens by itself, and what it leaves in the middle.   Part 3  how long psi has to live.
Loose clumps that tighten by themselves: Lynden-Bell & Wood 1968; the shape that they keep on the way, density ~ r^-2.21: Lynden-Bell & Eggleton 1980 (Cohn 1980). Least pile: two_waves_handover_check.py. Rough by factors of a few."""
import numpy as np
G=6.674e-11;c=2.998e8;hb=1.0546e-34;Ms=1.989e30;pc=3.0857e16;yr=3.156e7;ly=9.461e15;m=5.03*1.783e-27;MPl_m=1.2209e19/5.03;tm=6.582e-25/5.03/yr
print('1. WAVES OR DENTS')
h=2e-8;print(f'   loudest ripple: a drop of 1e11 Suns, 100,000 light-years away, moves things by {h:.0e} of their distance and back (topic 34). A floater drifts only by the square of the wave: {h*h:.0e} per swing, so ~{1/h**2:.0e} swings of that loudness for one gathering')
f=.4*1e6*1.783e-27;print(f'   the dents of the scraps themselves: at the density near the Sun ({f:.0e} kg/m3) they close in {np.sqrt(3*np.pi/32/G/f)/yr:.0e} years')
print('2. A LOOSE CLUMP WITHOUT A HOLE IN IT, GRAVITY ALONE')
least=((4e23,'weakest push allowed'),(8e25,'lam 1e-4'),(8e26,'lam 1e-2'));a=2.21
for M in (1e6,1e9,1e12):
    rho=.02*Ms/pc**3;Mc=.1*M*Ms;r=(3*Mc/4/np.pi/rho)**(1/3);v=np.sqrt(G*Mc/r/3);td=np.sqrt(3*np.pi/32/G/rho)/yr;N=M*Ms/m;t=16*.14*N/np.log(.4*N)*td
    D=rho/m*(np.sqrt(2*np.pi)*hb/m/v)**3;x=D**(1/(a-1.5*(a-2)));Mq=Mc*x**(3-a);vq=v*x**(-(a-2)/2);xr=(v/(.3*c))**(2/(a-2))
    print(f'   {M:.0e} Suns, {v/1e3:.0f} km/s: tightens in ~{t:.0e} years. When its middle is full (one grain per state) that middle weighs {Mq:.0e} kg, grains at {vq/1e3:.0f} km/s. Going on without that stop to 0.3 c it would weigh {Mc*xr**(3-a):.0e} kg')
print('   so the middle turns into a cold ball first, and the ball has to grow to the least pile: '+', '.join(f'{x:.0e} kg ({n})' for x,n in least))
print('3. HOW LONG psi HAS TO LIVE')
print('   a clump that loses grains widens (R ~ 1/M) and its tightening slows (time ~ 1/M), so a life T gives at most T/t of the way: T has to be longer than the times of part 2')
print('   measured: more than 1.6e11 years (Audren et al. 2014)')
for d in (5,6,7,8): print(f'   if the count breaks at order {d-4} of gravity: ~{tm*MPl_m**(2*(d-4)):.0e} years')
