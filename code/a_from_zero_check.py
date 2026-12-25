#!/usr/bin/env python3
"""Topic 92: field A is zero in U0, and every zone has its own (author, 25 December 2026; A = 0 in U0 since October 2026).  Then what lifts A from zero inside a zone, and what does A = 0 do to the dark grain psi in U0?
What a light field does while space widens fast: it trembles, H/2pi per e-fold (Vilenkin & Ford 1982; Starobinsky 1982); as the start of a push: Malquarti & Liddle 2002, Ringeval et al. 2010.
With a faint tie to curvature, -xi R A^2/2 with xi < 0, the trembling grows by itself while space widens fast, and does nothing where space is still: Glavan, Prokopec & Starobinsky 2018, <A^2> = H^2/(32 pi^2 |xi|) (exp(8|xi|N) - 1).
A and all fields in reduced Planck masses, V = m^2 A^2/2.  Seconds; stands alone."""
import numpy as np
from math import pi,sqrt,exp,log
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
P=print;As=2.1e-9;MP=2.435e18;GeVs=6.582e-25;yr=3.156e7
# ---- 1. how A has to start, m by m: flat, matter + A, today = 0.31 matter; time unit 1/H0
def go(Ai,m,x1=0.,k=0.,Om=.31,Or=9e-5,x0=-9.):
    g=lambda A:exp(k*(A-Ai))
    wc=Om*.843;wb=Om*.157
    def H2(x,A,q): return (wb*exp(-3*x)+wc*g(A)*exp(-3*x)+Or*exp(-4*x)+m*m*A*A/6)/(1-q*q/6)
    def f(x,y):
        A,q=y;h=H2(x,A,q);md=(wb+wc*g(A))*exp(-3*x);dH=-.5*(3*md+4*Or*exp(-4*x))/h-.5*q*q
        return [q,-(3+dH)*q-(m*m*A+3*k*wc*g(A)*exp(-3*x))/h]
    s=solve_ivp(f,(x0,x1),[Ai,0.],method='LSODA',rtol=1e-8,atol=1e-10,dense_output=True);return s,H2
def start(m,k=0.): return brentq(lambda a:(lambda s,H2:H2(0.,*s.y[:,-1])-1)(*go(a,m,k=k)),1.,12.)
P('1. HOW FAR FROM ZERO A HAS TO START (reduced Planck masses)')
AI={m:start(m) for m in (.5,.8,1.)}
for m,a in AI.items(): P(f'   m = {m} H0: A starts at {a:.2f}')
def speeds(a,steady):
    s,H2=go(a,1.,2.5,Or=0.,x0=-5.);x=np.linspace(-4,2.5,2601);A,q=s.sol(x);h=np.array([H2(*i) for i in zip(x,A,q)]);v=A*A/6;d=h*q*q*4/6-2*v+.31*np.exp(-3*x);n=np.argmax(A<0) if steady and (A<0).any() else len(x);return (d[:n]<0).any()          # (rho + 3p)/3 = 4K/3 - 2V/3 + matter, with K/3 = H^2 q^2/6 and V/3 = m^2 A^2/6
def least(steady):
    lo,hi=.1,3.
    for _ in range(12):
        mid=(lo+hi)/2;lo,hi=(lo,mid) if speeds(mid,steady) else (mid,hi)
    return hi
AM=least(True);P(f'   a zone whose A starts below {AM:.2f} has no speeding up like ours, whatever m is; between {least(False):.2f} and that only in short spells, each time A stands still as it swings to and fro')
# ---- 2. trembling alone
P('2. TREMBLING ALONE, from exactly zero')
r=.0042;H=pi*sqrt(As*r/2);kap=H/2/pi;P(f'   plateau of the chain (r = {r}): H = {H:.2e} = {H*MP:.2e} GeV; one kick per e-fold {kap:.2e}')
for N in (1e4,1e6,6e8): P(f'   after {N:.0e} e-folds A is typically {kap*sqrt(N):.1e}')
need=(AI[.8]/kap)**2;S=8*pi**2/H**2;P(f'   {AI[.8]:.2f} needs {need:.1e} e-folds, {need/6e8:.0e} times the longest run of the chain, which gives {AI[.8]/(kap*sqrt(6e8)):.0f} times too little; entropy of the plateau 8 pi^2/H^2 = {S:.1e} (longer than ~S/12 only where it goes on for ever: Arkani-Hamed et al. 2007)')
# ---- 3. with a faint tie to curvature
P('3. WITH A FAINT TIE TO CURVATURE (Glavan, Prokopec & Starobinsky 2018)')
rms=lambda xi,N:sqrt(kap*kap/(8*xi)*np.expm1(8*xi*N))
def xin(N,a): return brentq(lambda l:log(rms(10**l,N)/a),-14,log(40/N)/log(10))
A0=go(AI[.8],.8)[0].y[0,-1];lim=sqrt(1/(2*4e4))/(2*A0);P(f'   today A = {A0:.2f}. Solar System (Cassini, Bertotti et al. 2003: Brans-Dicke number above 40,000) allows |xi| up to {lim:.1e}')
for N in (3e3,1e4,1e6,6e8):
    x=10**xin(N,AI[.8]);x1=10**xin(N,AM);P(f'   {N:.0e} e-folds: |xi| = {x:.1e} gives {rms(x,N):.2f} ({"allowed" if x<lim else "NOT allowed"}); 1% more e-folds would give {rms(x,1.01*N):.2f}; today it changes the pull on A by {100*x*12*.77/.64:.2g}%')
x=10**xin(1e4,AI[.8]);P(f'   the same |xi| = {x:.1e} in other zones: '+', '.join(f'{N:.0f} e-folds -> {rms(x,N):.2g}' for N in (5000,8000,9000,9500,10000,10500,11000)))
P(f'   in U0: no widening, curvature zero, so the tie does nothing and A stays at its floor. In the pile: about one e-fold of fall, growth by exp(4|xi|) = 1 + {4*x:.0e}, nothing')
# ---- 4. evenness
P('4. EVENNESS IN OUR SKY');P(f'   A differs across our sky by ~{kap*sqrt(60)/AI[.8]:.0e} of itself; weight of the dark grain (k up to 0.056) by ~{.056*kap*sqrt(60):.0e}, against ripples of {sqrt(As):.1e}: power ratio {(.056*kap)**2/As:.0e} (Planck 2018 allows 0.038)')
# ---- 5. weight of psi where A = 0
P('5. THE DARK GRAIN WHERE A = 0 (weight ~ exp(k A), topic 72, the two fits k = -0.047 and +0.056 at m = 0.8)')
for k in (-.047,.056):
    a=start(.8,k);s,_=go(a,.8,k=k);An=s.y[0,-1];now=exp(k*(An-a));u=exp(-k*An);P(f'   k = {k:+.3f}: A starts {a:.2f}, now {An:.2f}; grain lighter now than at the first light by {100*(1-now):.1f}%; in U0 {u:.3f} times today: {5.03*u:.2f} GeV if 5.03 today. Greatest pile x {u**-2:.2f}: {8.0e25*u**-2:.1e} kg ({13.4*u**-2:.0f} Earths); knocks per kg x {u**-3:.2f}, so gathering time x {u**3:.2f}; its hole {23.6*u**-2:.0f} cm across, {1.5e-3*u**2:.1e} K, {1.3e54*u**-6:.1e} years (as M^3) or {u**-4:.2f} times the 1e17 or so (as M^2)')
# ---- 6. what A does when a zone has gone still
m=.8*67.4/3.0857e19;P('6. WHEN A ZONE GOES STILL');P(f'   one quantum of A: wave {2.998e8/m/9.461e24:.0f} billion light-years/2pi long, one swing {2*pi/m/yr/1e9:.0f} billion years; its energy thins as 1/volume, and A goes back to zero')
