#!/usr/bin/env python3
"""Topic 93: zones are separate, so 2.7 is simply what ours got (author, 25 December 2026).  Is 2.7 an odd value to get?
Same matter, light and ripples in every zone; only the start value of A differs (V = m^2 A^2/2, m = 0.8 H0, reduced Planck masses).  How much matter has gathered into galaxies, and which values leave none?
The reading (a value that differs from place to place, and is seen only where galaxies can form) belongs to Weinberg 1987 and Martel, Shapiro & Weinberg 1998; shares by Sheth & Tormen 1999.
Needs clumps_meet_how_often_check.py (ripples) in LMU_CODE.  Seconds."""
import sys,os,io,contextlib,numpy as np
from math import erfc
from scipy.integrate import solve_ivp
sys.path.insert(0,os.environ.get('LMU_CODE',os.path.dirname(os.path.abspath(__file__))))
with contextlib.redirect_stdout(io.StringIO()): import clumps_meet_how_often_check as Q
Om,Or,m,T0=.31,9e-5,.8,977.8/67.4
def zone(Ai,xe=9.,x0=-7.):
    def H2(x,A,q): return (Om*np.exp(-3*x)+Or*np.exp(-4*x)+m*m*A*A/6)/(1-q*q/6)
    def f(x,y):
        A,q,d,e,t=y;h=H2(x,A,q);dH=-.5*(3*Om*np.exp(-3*x)+4*Or*np.exp(-4*x))/h-.5*q*q
        return [q,-(3+dH)*q-m*m*A/h,e,-(2+dH)*e+1.5*Om*np.exp(-3*x)/h*d,h**-.5]
    late=lambda x,y:y[4]*T0-100.;late.terminal=True
    s=solve_ivp(f,(x0,xe),[Ai,0.,np.exp(x0),np.exp(x0),2/3*Om**-.5*np.exp(1.5*x0)],method='LSODA',rtol=1e-7,atol=1e-10,events=late,dense_output=True);x=np.linspace(x0,s.t[-1],6000);y=s.sol(x);return x,y[4]*T0,y[2]
xo,to,do=zone(2.71);D0=np.interp(0.,xo,do);S=np.sqrt(Q.S(1e12))
def share(sig):                                                                   # matter in clumps heavier than M: Sheth & Tormen
    nu=np.linspace(1.686/sig,1.686/sig+12,6000);a,p,Am=.707,.3,.3222;return np.trapezoid(Am*np.sqrt(2*a/np.pi)*(1+(a*nu*nu)**-p)*np.exp(-a*nu*nu/2),nu)
print(f'ripples on the scale of a galaxy like ours (1e12 Suns) today: {S:.2f}');print('A at the start | push against matter today, times ours | matter in clumps above 1e12 Suns after 5, 13.8 and 50 billion years')
for A in (0.,.026,1.3,2.0,2.71,4.,6.,10.,15.,20.,30.,50.):
    x,t,d=zone(A);o=[share(S*np.interp(u,t,d)/D0) for u in (5.,13.8,50.)];print(f'   {A:6.3f} | {(A/2.71)**2:8.3f} | '+', '.join(f'{100*i:.2g}%' for i in o))
r=share(S*np.interp(13.8,to,do)/D0);g=np.geomspace(2.71,80,60);v=np.array([(lambda z:share(S*np.interp(13.8,z[1],z[2])/D0))(zone(a)) for a in g])
for k in (2,10,100): print(f'   {k} times fewer galaxies than here at 13.8 billion years: A = {np.interp(-np.log(r/k),-np.log(np.maximum(v,1e-300)),g):.1f}')
