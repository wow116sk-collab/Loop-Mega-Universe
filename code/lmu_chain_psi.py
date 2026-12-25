#!/usr/bin/env python3
"""V3.36 (draft): one round of the loop as one chain, C1 to C12, with the light dark grain psi (boson, 5.03 GeV, pushes itself with strength lam) as the slow remains.
Each link takes what an earlier one gives.  C1, C2, C9 to C12 are those of lmu_chain.py (V3.35); C3 to C8 are new, by the author's decision of 25 December 2026 that psi is a boson.
Worked through for one set: lam = 1e-4, a clump of 1e6 Suns, burst of 1e11 GeV; the ranges for other pushes are in psi_chain_check.py (topic 86).
Uses: lmu_chain.py, two_waves_handover_check.py, ball_past_its_limit_check.py, clumps_meet_how_often_check.py, psi_chain_check.py.  Needs gcc, numpy, scipy.  About a minute."""
import sys,os,io,contextlib,numpy as np
sys.path.insert(0,os.environ.get('LMU_CODE',os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): import psi_chain_check as X, clumps_meet_how_often_check as Q
W,B,L=X.W,X.B,X.L;G,c,hb,kB,yr,Ms=X.G,X.c,X.hb,X.kB,X.yr,X.Ms;P,c_=W.P,W.c_
LAM,CL,TB=1e-4,1e6,1e11
def run(T,l=LAM,q=0.,rc=None,h=.04,**kw):
    y,R0,T2,H=W.start(X.kap(T),l,**kw);o=np.zeros(16);X.lib.run(P(np.array([X.m,X.kap(T),l,X.md/X.MP,rc or W.rc,R0,T2,q*3*H*H])),P(y),P(o),c_(h),P(np.zeros(4)),0)
    return dict(share=o[0],flip=o[4],top=o[8],N=(X.roll(min(o[8],60)) if o[10] and o[8]>1 else 0.),rho=3*H*H*X.U)
if __name__=='__main__':
    N=L.Nstar(TB)[0];ns,r=L.tilt(N);print(f'C1, C2  burst {TB:.0e} GeV: N {N:.1f}, n_s {ns:.4f}, r {r:.4f}; mass of a quantum of the plateau field {X.m*X.MP:.4g} GeV; plateau {L.rpl:.1e} kg/m3')
    M=B.Mmax(LAM);print(f'C3  greatest mass of a ball of psi, lam {LAM:.0e}: {M:.2e} kg = {M/5.972e24:.1f} Earths; least patch for the plateau {L.Mh*1e3:.2f} g; the pile is {M/L.Mh:.0e} times that')
    q=B.middle(CL,LAM);t=B.tknock(CL,LAM);print(f'C4  clump {CL:.0e} Suns gathers in {t:.1e} years; middle {q[1]:.1e} kg, disorder {q[3]:.1f} per grain, has to grow {M/q[1]:.0f} times to the limit')
    x=np.linspace(np.log(10**5.5),np.log(10**6.5),41);S=np.array([Q.S(np.exp(v)) for v in x]);nu=1.686/np.sqrt(S);F=.3222*np.sqrt(2*.707/np.pi)*nu*np.exp(-.707*nu**2/2)*(1+(.707*nu**2)**-.3);dl=-np.gradient(np.log(np.sqrt(S)),x);fr=np.trapezoid(F*dl,x)
    al=1-Q.eaten(CL,2*CL,Q.grow(t));n=8e53*fr*al/(CL*Ms);print(f'    dark matter in clumps of 10^5.5 to 10^6.5 Suns today {100*fr:.1f}%; not swallowed by {t:.0e} years: {100*al:.0f}%; so about {n:.0e} births from the part that we see (one pile for each clump), {n*M/8e53:.0e} of its dark matter')
    R=2*G*M/c**2;print(f'C5  hole {100*R:.1f} cm, {hb*c**3/(8*np.pi*G*M*kB):.1e} K, gone after {X.life(M):.1e} years; in = out = {M*c**2:.1e} J; the last {L.Mh*1e3:.2f} g go in {X.life(L.Mh)*yr:.0e} s, {L.Mh/M:.0e} of it')
    le=W.least(LAM);xl=(le/TB)**2;up=W.Tof(np.sqrt(2*LAM));print(f'C6  the coupling Phi - psi: least burst that hands over {le:.1e} GeV if Phi dies into psi alone, so at {TB:.0e} GeV at least {100*xl:.1f}% of Phi has to die into psi; greatest {up:.1e} GeV (else the empty state is not the lowest)')
    rs=[run(T,flat=f) for T in (1.7e10,3e10,TB,1e12,6e12) for f in (1.,.8,.6,.4,.2)]
    print(f"    {sum(z['N']>81 for z in rs)} of {len(rs)} runs (burst as felt by psi 1.7e10, that is {100*.17**2:.1f}% of {TB:.0e}, to 6e12 GeV; five shapes of swing): field at the flip {min(z['flip'] for z in rs):.1f} to {max(z['flip'] for z in rs):.1f} M_P, roll starts at {min(z['top'] for z in rs):.1f} to {max(z['top'] for z in rs):.1f} M_P, e-folds {min(z['N'] for z in rs):.0e} to {max(z['N'] for z in rs):.0e}; round swings {min(z['N'] for z in rs[::5]):.0e} to {max(z['N'] for z in rs[::5]):.0e}")
    a,b=0.,np.log10(W.rc/3/X.m**2)
    for _ in range(16):
        z=(a+b)/2
        if run(TB,rc=3*X.m**2*10**z)['N']>81: b=z
        else: a=z
    print(f'    the ceiling has to lie {10**b:.0f} times above the plateau or more (round swing); it lies {W.rc/3/X.m**2:.0e} times above')
    tq=X.tol(X.kap(TB),LAM);need=1/np.sqrt(tq*np.sqrt(X.den(M)/run(TB)['rho']));print(f'    as it closes ({X.den(M):.0e} kg/m3) it has to be round to 1 part in {need:.0e}')
    n0=X.md;print(f'C8  one grain psi for each proton or neutron: {.12*1.0538e-5/X.md/2891.2:.2e} and {.02237*1.0538e-5/.93827/2891.2:.2e} per unit of disorder; excess needed 1 in {2*.75*TB/(X.m*X.MP)/(.12*1.0538e-5/X.md/2891.2):.0e}')
    lo=max(3.5e10,le);print(f'    window of the burst for lam {LAM:.0e}: {lo:.1e} to {up:.1e} GeV if Phi dies into psi alone: '+' | '.join(f'{T:.1e}: n_s {L.tilt(L.Nstar(T)[0])[0]:.4f}, r {L.tilt(L.Nstar(T)[0])[1]:.4f}' for T in (lo,TB,up,up/np.sqrt(.029)))+f'; the last if only 2.9% of the burst goes to psi, and then at least {le/np.sqrt(.029):.1e}')
    print('RANGE over the push: greatest ball; clump of 1e6 Suns gathers; middle and its disorder per grain; hole and its life; least and greatest burst if Phi dies into psi alone (over 0.17 if 2.9% does); knocks')
    for l in (1e-6,1e-5,1e-4,1e-3,1e-2):
        Ml=B.Mmax(l);ql=B.middle(1e6,l);w=float(ql[3]);ll=W.least(l,warm=(w,10.)) if w>3 else W.least(l);print(f'    lam {l:.0e}: {Ml:.1e} kg | {B.tknock(1e6,l):.0e} years | {ql[1]:.1e} kg, {w:.1f} | {200*G*Ml/c**2:.1f} cm, {X.life(Ml):.0e} years | {ll:.1e} to {W.Tof(np.sqrt(2*l)):.1e} GeV | {10*B.sig(l):.0e} cm2/g')
    print(f'    how light psi is: the coupling would push the square of its weight up by about (kappa m)^2/16 pi^2, {(X.kap(TB)*X.m*X.MP)**2/16/np.pi**2/X.md**2:.0e} times what it is')
    gr=M/(X.md*1.78266e-27);S1=q[3]*gr;S2=4*np.pi*G*M**2/(hb*c);print(f'C12 disorder: pile {S1:.0e} -> its hole {S2:.0e} -> our start {L.S2:.0e} -> holes and light as in lmu_chain.py; {gr:.0e} grains in the pile')
