#!/usr/bin/env python3
"""The links C1 to C8 of the loop with the light dark grain psi (boson, 5.03 GeV, pushes itself with strength lam) in the place of the 9.4 g balls of V3.35.  Used by V3.36; the author settled on 25 December 2026 that psi is a boson.
Question of topic 86: can bridge 1 be closed all along the chain, each link taking what the one before gives?  psi as a boson is way 2 of topic 80.
Taken over: hand-over of the two waves (two_waves_handover_check.py, topic 80), clumps, middles and greatest balls (ball_past_its_limit_check.py, topic 82), plateau and tilt (lmu_chain.py).
New here: (1) one table from C1 to C8; (2) runs whose push, cold or heat come from the clumps themselves; (3) what a fall that is not round does to it: shear, an energy that grows as a^-6
(Belinskii, Khalatnikov & Lifshitz 1970; Erickson, Wesley, Steinhardt & Turok 2004), put into the same runs; (4) how the burst has to share its energy (N_eff) and its charge (Kaplan, Luty & Zurek 2009).
Limits: space even, shear the same everywhere, the ceiling used in its round form (exact before the ceiling, not at it). Bath of the warm piles: 10 light kinds, as in topic 80. Needs gcc and the other files of code/. About a minute."""
import sys,os,io,contextlib,ctypes,subprocess,tempfile,numpy as np
sys.path.insert(0,os.environ.get('LMU_CODE',os.path.dirname(os.path.abspath(__file__))))
with contextlib.redirect_stdout(io.StringIO()): import two_waves_handover_check as W, ball_past_its_limit_check as B, lmu_chain as L
from cold_ball_and_flip import roll
def sub(s,a,b): assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
C=W.CSRC
C=sub(C,'C,R0=0,T2=0;','C,R0=0,T2=0,SH=0;');C=sub(C,'rb=R0*a2_*a2_;','rb=R0*a2_*a2_,sh_=SH*a2_*a2_*a2_;');C=sub(C,'e->kin=kf+kp+2*rb/3;','e->kin=kf+kp+2*rb/3+sh_;')
C=sub(C,'+C*t*Re+rb;','+C*t*Re+rb+sh_;');C=sub(C,'R0=par[5];T2=par[6];','R0=par[5];T2=par[6];SH=par[7];')
d=tempfile.mkdtemp();open(d+'/a.c','w').write(C);subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',d+'/a.so',d+'/a.c','-lm'],check=True)
lib=ctypes.CDLL(d+'/a.so');P,c_,m=W.P,W.c_,W.m;MP,MPl,md=W.MP,W.MPl,W.md
G,c,hb,kB=6.6743e-11,2.99792458e8,1.054571817e-34,1.380649e-23;yr=3.15576e7;Ms=1.98847e30
rhoP=c**5/(hb*G*G);U=rhoP/(8*np.pi)**2                                    # kg/m3 in one M_P^4
kap,Tof=W.kap,W.Tof
def fall(k,l,q=0.,h=.04,**kw):
    """as W.fall, with shear holding q times the energy of the rest at the start of the run"""
    a=W.start(k,l,**kw)
    if a is None: return None
    y,R0,T2,H=a;o=np.zeros(16);lib.run(P(np.array([m,k,l,md/MP,W.rc,R0,T2,q*3*H*H])),P(y),P(o),c_(h),P(np.zeros(4)),0)
    return dict(share=o[0],N=(roll(min(o[8],60)) if o[10] and o[8]>1 else 0.),rho=3*H*H,H=H,ok=bool(o[10]))
den=lambda M:3*c**6/(32*np.pi*G**3*M**2)                                                # mean density of a pile as it closes
life=lambda M:5120*np.pi*G**2*M**3/(hb*c**4)/yr
def tol(k,l,**kw):
    """largest share of shear at the start that still gives more than 81 e-folds"""
    if not (lambda r:r and r['N']>81)(fall(k,l,**kw)): return None
    lo,hi=-16.,6.
    for _ in range(20):
        x=(lo+hi)/2
        if fall(k,l,q=10**x,**kw)['N']>81: lo=x
        else: hi=x
    return 10**lo
if __name__=='__main__':
    LAM=(3e-9,1e-6,1e-4,1e-3,1e-2);CL=(1e6,1e9,1e12);mG=m*MP
    print('0. CHECKS');a=W.fall(kap(1e11),1e-2);b=fall(kap(1e11),1e-2);print(f"   without shear the changed program gives what topic 80 gave: share {b['share']:.4f} / {a['share']:.4f}, e-folds {b['N']:.3e} / {a['N']:.3e}")
    a=fall(0.,1e-2,q=0.);print(f"   no coupling: share {a['share']:.0e}, e-folds {a['N']:.0f}")
    print('\nC3. THE GREATEST MASS (Colpi, Shapiro & Wasserman 1986)')
    for l in LAM: M=B.Mmax(l);print(f'   lam {l:.0e}: {M:.1e} kg = {M/Ms:.0e} Suns = {M/5.972e24:.2g} Earths; the plateau asks for {L.Mh*1e3:.2f} g, {M/L.Mh:.0e} times less, and with the E-model 8.6 g: no longer a choice between the two')
    print('\nC4. WHAT GATHERS, FROM TOPIC 82: time; the middle that forms: mass, disorder per grain; pile that falls in')
    PILE={}
    for l in LAM:
        row=[]
        for M in CL:
            q=B.middle(M,l);at=q[1]>B.Mmax(l);Mp=max(q[1],B.Mmax(l));cold=q[3]<3;PILE[l,M]=(Mp,None if cold else float(q[3]),at);row.append(f"{M:.0e} Suns: {B.tknock(M,l):.0e} years, {q[1]:.1e} kg, {q[3]:.1f} ({'cold' if cold else 'warm'}), {'falls at once' if at else 'grows to the limit'}")
        print(f'   lam {l:.0e}: '+' | '.join(row))
    print(f'   one pile per clump of 1e12 Suns: the dark matter that we see, 8e53 kg, is {8e53/(1e12*Ms):.0e} such clumps, so births per zone are not short; a single pile takes at most {max(p[0] for p in PILE.values())/(1e12*Ms):.0e} of its clump')
    print('\nC5. WHAT U0 SEES')
    for M in (1.2*L.Mc,B.Mmax(3e-9),B.Mmax(1e-2),max(p[0] for p in PILE.values())):
        print(f'   {M:.2e} kg: hole of {2*G*M/c**2:.1e} m at {hb*c**3/(8*np.pi*G*M*kB):.1e} K, gone after {life(M):.1e} years; its last 8.25 g leave in {life(L.Mh)*yr:.0e} s, that is {L.Mh/M:.0e} of what it gives back')
    print('\nC6. FALL, HAND-OVER, CEILING, FLIP: push, cold and heat as the clumps give them')
    n=good=0;lowN=1e99;shr=[];bad=[]
    for l in LAM:
        Ts=[t for t in (3e10,1e11,1e12,1e13) if kap(t)**2<2*l]
        seen=set()
        for M in CL:
            s=PILE[l,M][1];key=None if s is None else round(s,1)
            if key in seen: continue
            seen.add(key)
            for T in Ts:
                for fl in ((1.,.6,.2) if s is None else (1.,.6)):
                    r=fall(kap(T),l,flat=fl,**({} if s is None else dict(warm=(s,10.))));n+=1
                    if r and r['N']>81: good+=1;lowN=min(lowN,r['N']);shr.append(r['share'])
                    else: bad.append((l,None if key is None else float(key),T,fl,None if r is None else round(float(r['N']),1)))
    print(f'   {good} of {n} runs reach the plateau with more than 81 e-folds; least {lowN:.0e}; share of the energy in Phi at H = m/12: {min(shr):.0e} to {max(shr):.2f}');print('   those that do not (lam, disorder, burst by the coupling to psi alone in GeV, shape of the swing, e-folds): ',bad)
    print('\nC6b. A FALL THAT IS NOT ROUND. shear: share of the rest that the start of the run bears; the same taken back to when the pile closes (share falls as density^(1/2)); as roundness')
    TOL={}
    for l,T in ((3e-9,3e10),(1e-6,1.7e10),(1e-6,1e11),(1e-4,1.7e10),(1e-4,1e11),(1e-2,1e11),(1e-2,1e13)):
        t=tol(kap(T),l);t2=tol(kap(T),l,h=.02) if l==1e-4 and T==1e11 else None
        if t is None: print(f'   lam {l:.0e}, {T:.0e}: does not work even without shear');continue
        rs=fall(kap(T),l)['rho']*U;Mb=B.Mmax(l);q=t*np.sqrt(den(Mb)/rs);TOL[l,T]=(t,q);print(f"   lam {l:.0e}, {T:.0e} GeV: bears {t:.2g}{'' if t2 is None else f' (half the step: {t2:.2g})'}; density {den(Mb):.0e} -> {rs:.0e} kg/m3; as it closes {q:.0e}, so round to 1 part in {1/np.sqrt(q):.0e}; a neighbour as heavy has to be {q**(-1/6):.0e} ball widths away, {q**(-1/6)*2*G*Mb/c**2*5:.0e} m")
    print(f'   beside it the ball of 11.3 g of V3.35: closes at {den(1.2*L.Mc):.1e} kg/m3, the plateau has {L.rpl:.1e}: hardly any road on which shear could grow')
    print('\nC6c. WHICH PILES ARE ROUND ENOUGH?  ball at rest in the middle of a clump of 1e6 Suns, that grows until it passes the limit')
    mk=B.m;ENV={}
    for l,T in ((1e-6,1.7e10),(1e-4,1.7e10),(1e-3,1e12),(1e-2,1e12)):
        q=B.middle(1e6,l);sg=float(q[3]);env=mk*np.exp(2.5-sg)*(mk*q[2]/(np.sqrt(2*np.pi)*hb))**3;Mb=B.Mmax(l);e=env/den(Mb);ENV[l]=e
        for nm,kw in (('cold',{}),)+((('warm, disorder %.1f'%sg,dict(warm=(sg,10.))),) if sg>=3 else ()):
            t=tol(kap(T),l,**kw)
            if t is None: print(f'   lam {l:.0e}, {nm}, {T:.1e} GeV: does not reach the plateau even when round');continue
            need=1/np.sqrt(t*np.sqrt(den(Mb)/(fall(kap(T),l,**kw)['rho']*U)));print(f'   lam {l:.0e}, {nm}, {T:.1e} GeV: middle round it, grains at {q[2]/1e3:.1f} km/s, {env:.0e} kg/m3 against {den(Mb):.0e} in the ball: even wholly lopsided it pulls the ball out of round by 1 part in {1/e:.0e}; allowed 1 part in {need:.0e}: {"passes by %.0e times"%(1/e/need) if 1/e>need else "does not pass, short by %.0e times"%(need*e)}')
        print(f'      hole {2*G*Mb/c**2*100:.1f} cm, gone after {life(Mb):.0e} years, {hb*c**3/(8*np.pi*G*Mb*kB):.1e} K')
    print('   NOT RUN, an estimate only: a ball that turns, or two balls whose joining itself goes past the limit, is out of round by some 1 part in 1 to 100, which would be far too much')
    print('\nC6d. THE ROAD THAT IS LEFT, all numbers of one kind: clump of 1e6 Suns, cold ball at rest, with the shear that its surroundings give; burst 1e11 GeV')
    n=g_=0;Ns=[];sh=[]
    for l in (1e-6,3e-6,1e-5,1e-4):
        e=np.interp(np.log(l),np.log([1e-6,1e-4]),np.log([ENV[1e-6],ENV[1e-4]]));e=np.exp(e)
        for T in (1.7e10,1e11):
            for fl in (1.,.8,.6,.4,.2):
                r0=fall(kap(T),l,flat=fl);q=e*e*np.sqrt(r0['rho']*U/den(B.Mmax(l)));r=fall(kap(T),l,q=q,flat=fl);n+=1
                if r['N']>81: g_+=1;Ns.append(r['N']);sh.append(r['share'])
                else: print('      fails:',l,T,fl,r['N'])
    print(f'   {g_} of {n} runs reach the plateau; e-folds {min(Ns):.0e} to {max(Ns):.0e}; share in Phi at H = m/12: 94 to 100% for round swings, down to {min(sh):.0e} for flat ones (it goes on after that); 1.7e10 is a burst of 1e11 GeV of which 2.9% goes to psi')
    print('\nC7. e-folds: see C6. C2 and C8. THE BURST')
    s0=2891.2;need=.12*1.0538e-5/md/s0;bar=.02237*1.0538e-5/.93827/s0
    print(f'   needed today: {need:.2e} grains psi per unit of disorder, and {bar:.2e} protons and neutrons: one for one, which is how the weight 5.03 GeV was chosen (Kaplan, Luty & Zurek 2009)')
    for T in (1e11,1e13): y=2*.75*T/mG;print(f'   burst at {T:.0e} GeV: if every Phi gave two psi, {y:.1e} per unit of disorder, {y/need:.0e} times too many. So psi and anti-psi have to burn away, and Phi needs an excess of one sign of 1 in {y/need:.0e}')
    dN=8/7*(11/4)**(4/3)*(106.75/2)*(3.91/106.75)**(4/3);room=2.990+2*.070-3.044;x=room/dN/(1+room/dN);print(f'   light that psi leaves in the dark: Delta N_eff = {dN:.2f} x/(1-x) for a share x of the burst; measured 2.990 +- 0.070 against 3.044 leaves {room:.3f}: x below {100*x:.1f}% (95%)')
    print(f'   so either psi burns into ordinary matter, or Phi dies into psi for at most {100*x:.1f}%. In the second case the coupling to psi is that of a burst {np.sqrt(x):.2f} times as hot, and the least burst that hands over goes up')
    for l in (1e-6,1e-4,1e-2): t=W.least(l);print(f'      lam {l:.0e}: least burst {t:.1e} GeV if Phi dies into psi alone, {t/np.sqrt(x):.1e} if only {100*x:.1f}% does')
    for l in LAM:
        s=[p[1] for (a_,M),p in PILE.items() if a_==l and p[1]]
        if s: t=W.least(l,warm=(max(s),10.));print(f"      lam {l:.0e}, warmest middle ({max(s):.0f}): least burst "+('fails' if t is None else f'{t:.1e} GeV, or {t/np.sqrt(x):.1e}'))
    for T in (3.5e10,1e11,4e11,1e13,None): N=L.Nstar(T)[0];ns,r=L.tilt(N);print(f"      burst {'at once' if T is None else '%.1e'%T}: n_s {ns:.4f} ({(ns-.9682)/.0032:+.1f} sigma; with DESI's distances {(ns-.9743)/.0034:+.1f}), r {r:.4f}")
    print('\nC12. DISORDER, in k');grains=lambda M:M/(md*1.78266e-27)
    for l,M in ((3e-9,1e6),(1e-2,1e12)): p=PILE[l,M];S1=(p[1] or 2.5)*grains(p[0]);S2=4*np.pi*G*p[0]**2/(hb*c);print(f'   pile {p[0]:.1e} kg: {S1:.0e} -> its hole {S2:.0e} -> the part that we see at the start {L.S2:.0e}: grows')
    print('\nLIFE OF THE COUNT, if gravity breaks it');[print(f'   order {n_}: {6.582e-25/md/yr*(MPl/md)**(2*n_):.0e} years') for n_ in (1,2)]
