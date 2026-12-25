#!/usr/bin/env python3
"""Why the plateau of LMU is the T-model: link C3 (M_c >= M_*) for the T-model and for the E-model.   (asked and decided by the author, 2026-12-25)
T-model: V = V0 tanh^2(phi/sqrt6 M_P).   E-model: V = V0 (1 - exp(-sqrt(2/3) phi/M_P))^2, at alpha = 1 Starobinsky's curve.   Names: Carrasco, Kallosh & Linde 2015.
Same programs as the chain: star() of cold_ball_and_flip.py for the ball, the formulas of lmu_chain.py for the ripples and the e-folds.   Units: M_P = 1 unless said."""
import sys,os,io,contextlib,numpy as np
from scipy.optimize import brentq
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cold_ball_and_flip import star,free,plateau
with contextlib.redirect_stdout(io.StringIO()): import lmu_chain as L
a=np.sqrt(2/3);s6=np.sqrt(6);gram=L.MPl*1e3
class E_abs:                                   # E-model written in |phi| so that a charge is kept; same field space as the T-model; m = 1, V0 = 3/4
    V=staticmethod(lambda p:.75*(1-np.exp(-a*p))**2);dV=staticmethod(lambda p:1.5*a*np.exp(-a*p)*(1-np.exp(-a*p)));K=plateau.K;dK=plateau.dK
class E_flat(E_abs): K=free.K;dK=free.dK        # the same with a flat field space
print('1. MASS OF ONE QUANTUM at the same height V0:  T: m^2 = V0/3;  E: m^2 = 4 V0/3.  m_E/m_T = 2 exactly')
d2=lambda f,x,h=1e-4:(f(x+h)-2*f(x)+f(x-h))/h**2
print(f'   checked by differences, curves of unit height: T {d2(lambda p:np.tanh(p/s6)**2,0.):.4f}, E {d2(lambda p:(1-np.exp(-a*p))**2,0.):.4f}')
print('2. WHY T: a ball in one state needs a kept charge (V free of the phase) and a phase that carries no energy where the field is at its floor')
print('   field space of both: disk, Z = tanh(phi/sqrt6) e^(i theta).  T: V = V0 |Z|^2, no phase in it.  E: V = V0 |2Z/(1+Z)|^2')
for p in (.05,.35,1.):
    z=np.tanh(p/s6);v=lambda th:abs(2*z*np.exp(1j*th)/(1+z*np.exp(1j*th)))**2;print(f'   |phi| = {p:.2f} M_P: E along theta = 0, 90, 180 degrees: {v(0):.4f}, {v(np.pi/2):.4f}, {v(np.pi):.4f} V0; highest over lowest {v(np.pi)/v(0):.2f}')
print('   E can be written free of its phase, in half-plane variables T = t + i chi, t = exp(-sqrt(2/3) phi): V = V0 (1-t)^2 (Linde, Wang, Welling, Yamada & Achucarro 2018)')
print(f'   but its kinetic term is (3/4) chi\'^2/t^2, and at the floor (t = 1) that is {.75/1**2:.2f} chi\'^2, not 0 as for T: {plateau.K(0.):.2f}. A running phase then costs energy everywhere, out to infinity: no ball with an end')
print('   E in |phi| keeps the charge but has a |phi|^3 term, so its third derivative jumps at phi = 0: put in by hand, used below only as a test')
print('3. GREATEST MASS OF A COLD BALL, c in M_c = c M_Pl^2/m')
c={}
for nm,f,P in (('free field (known: 0.633, Kaup 1968)',free,np.linspace(.32,.44,7)),('T-model',plateau,np.linspace(.24,.48,13)),('E-model in |phi|, same field space',E_abs,np.linspace(.30,1.20,31)),('E-model in |phi|, flat field space',E_flat,np.linspace(.30,1.20,31))):
    v=[(star(f,p)[0]/(8*np.pi),p) for p in P];k=int(np.argmax([q[0] for q in v]));c[nm]=v[k][0];print(f'   {nm}: c = {v[k][0]:.3f} at central field {v[k][1]:.2f} M_P'+('   <- at the end of the scan' if k in (0,len(P)-1) else ''),flush=True)
print('   E-model, one real field (no charge): a free one stops at 0.607 (Alcubierre et al. 2003); the pull of E on itself, lambda - 10 g^2/9 = %.2f m^2/M_P^2 < 0, lowers that'%(1.75*4/9-10/9*(2.25*a**3)**2))
cT=c['T-model'];cE=max(c['E-model in |phi|, same field space'],c['E-model in |phi|, flat field space'])
print('4. THE CHAIN WITH THE E-MODEL: C1 and C2 solved together, as in lmu_chain.py')
class T:
    V=staticmethod(lambda p:np.tanh(p/s6)**2);m2=1/3;N=staticmethod(lambda p:.75*np.cosh(2*p/s6))
class E:
    V=staticmethod(lambda p:(1-np.exp(-a*p))**2);m2=4/3;N=staticmethod(lambda p:.75*(np.exp(a*p)-a*p))
def chain(M,Tb):
    d=lambda p,h=1e-4:(M.V(p+h)-M.V(p-h))/2/h;ep=lambda p:.5*(d(p)/M.V(p))**2;et=lambda p:d2(M.V,p)/M.V(p)
    pe=brentq(lambda p:ep(p)-1,.2,3);pN=lambda N:brentq(lambda p:M.N(p)-M.N(pe)-N,pe,16)
    def out(N): p=pN(N);V0=L.As*24*np.pi**2*ep(p)/M.V(p);return V0,np.sqrt(V0*M.V(p)/3),1-6*ep(p)+2*et(p),16*ep(p)
    def f(N):
        V0,H,_,_=out(N);rend=V0*M.V(pe)*1.5*L.MPg**4;r=np.pi**2/30*106.75*Tb**4;k=.05/L.Mpc*L.hb*L.c/L.GeV
        return N-(np.log(H*L.MPg/k)+np.log(r/rend)/3+np.log((3.91/106.75)**(1/3)*L.kB*L.T0/L.GeV/Tb))
    N=brentq(f,20,80);V0,H,n,r=out(N);return N,V0,np.sqrt(M.m2*V0),H,n,r
res={}
for nm,M,cc in (('T',T,(('T-model',cT),)),('E',E,(('E in |phi|, best',cE),('E, one real field, upper bound',.607),('free complex field, for comparison',.633)))):
    for Tb in (3.5e10,1e11,4e11):
        N,V0,m,H,n,r=chain(M,Tb);Ms=4*np.pi/H/np.sqrt(8*np.pi)*gram
        print(f'   {nm}, T_b = {Tb:.1e} GeV: N = {N:.1f}, V0^(1/4) = {V0**.25*L.MPg:.2e} GeV, m = {m*L.MPg:.2e} GeV, H = {H*L.MPg:.2e} GeV, n_s = {n:.4f}, r = {r:.4f}, M_* = {Ms:.2f} g')
        for q,x in cc: Mc=x*np.sqrt(8*np.pi)/m*gram;print(f'        {q}: M_c = {Mc:.2f} g, M_c/M_* = {Mc/Ms:.2f}'+(' passes' if Mc>=Ms else ' FAILS'));res[nm,q,Tb]=(Mc,Ms,m,H)
print('5. WHY IT CANNOT PASS WITH E.  M_c/M_* = 2 c H/m, and H/m = sqrt(V/V0)/(sqrt3 m/sqrt(V0)): below 1 for T, below 1/2 for E')
for nm,M in (('T',T),('E',E)): N,V0,m,H,n,r=chain(M,1e11);print(f'   {nm}: H/m = {H/m:.3f}; needs c above {m/2/H:.3f}')
Mc,Ms,_,_=res['E','E in |phi|, best',1e11];print(f'   with E the ball gives way at {Mc:.1f} g, {Mc/Ms:.2f} of the least patch. A pile would have to hold {Ms/Mc:.2f} times the limit; two balls bring at most 2, two of 0.6 (link C4) 1.2')
print('6. T-MODELS OF ANOTHER alpha: V = V0 tanh^2(phi/sqrt(6 alpha)), K = (3 alpha/4) sinh^2(2 phi/sqrt(6 alpha)), burst at 1e11 GeV')
def Ta(al):
    q=np.sqrt(6*al)
    class F: V=staticmethod(lambda p:3*al*np.tanh(p/q)**2);dV=staticmethod(lambda p:q*np.tanh(p/q)/np.cosh(p/q)**2);K=staticmethod(lambda p:.75*al*np.sinh(2*p/q)**2);dK=staticmethod(lambda p:3*al/q*np.sinh(2*p/q)*np.cosh(2*p/q))
    class M: V=staticmethod(lambda p:np.tanh(p/q)**2);m2=1/(3*al);N=staticmethod(lambda p:.75*al*np.cosh(2*p/q))
    return F,M
def ratio(al,show=False):
    F,M=Ta(al);cc=max(star(F,p)[0]/(8*np.pi) for p in np.linspace(.22,.44,12));N,V0,m,H,n,r=chain(M,1e11);x=2*cc*H/m
    if show: print(f'   alpha = {al:.2f} (3 alpha = {3*al:.1f}): c = {cc:.3f}, n_s = {n:.4f}, r = {r:.4f}, M_c/M_* = {x:.2f}'+(' passes' if x>=1 else ' FAILS'),flush=True)
    return x,r
for k in range(1,8): ratio(k/3,True)
al=brentq(lambda x:ratio(x)[0]-1,.7,.9,xtol=2e-3);print(f'   M_c = M_* at alpha = {al:.2f}, r = {ratio(al)[1]:.4f}')
