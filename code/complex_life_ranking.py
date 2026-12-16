#!/usr/bin/env python3
"""Rank known small planets by the author's filter for COMPLEX life.

Filter (author; parts owned as named):
  1 warm   : liquid-water zone           Kopparapu et al. 2013/2014 limits
  2 old    : star older than ~4 Gyr      Catling+ 2005; Safonova+ 2016
  3 quiet  : slow, unsaturated rotator   Wright+ 2018 turnover time; flare stars set by hand
  4 air    : side of the cosmic shoreline Zahnle & Catling 2017; M-dwarf penalty Pass+ 2025
  5 solid  : small enough to be rocky    Rogers 2015 (radius); mass cut drawn 2-6 Earths
Reach (reported, NOT scored): can it be checked from the ELT site, or by transit?

score = product of the five pass-chances. It is a RELATIVE ranking under these
assumptions, not a probability of life. Monte Carlo shifts every assumption and
counts how often each planet stays in the top 5.
Input: complex_life_ranking_input.csv (NASA Exoplanet Archive pscomppars snapshot, 2026-12-16).
Known limits: Mars scores 0.5, so the score cannot see that a planet dried out; the LHS 1140 b
'solid' mark is hand-set (plain size cut would give ~0.1 and a score of ~0.08).
"""
import csv, math, random, sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'complex_life_ranking_input.csv')
phi=lambda z:0.5*(1+math.erf(z/math.sqrt(2)))
num=lambda x:float(x) if x not in('',None) else None
HZ={'RV':(1.776,2.136e-4,2.533e-8,-1.332e-11,-3.097e-15),'RG':(1.107,1.332e-4,1.580e-8,-8.308e-12,-1.931e-15),
    'MG':(0.356,6.171e-5,1.698e-9,-3.198e-12,-5.575e-16),'EM':(0.320,5.547e-5,1.526e-9,-2.874e-12,-5.011e-16)}
def S(k,T):
    t=max(2600,min(7200,T))-5780; a=HZ[k]; return sum(a[i]*t**i for i in range(5))
# ages missing from, or newer than, the archive default: (mean, sigma, source)
AGE={'Proxima Cen':(5.2,1.6,'Bohl 2026'),'Wolf 1061':(6.4,2.5,'Bohl 2026'),'GJ 1002':(7.5,3.6,'Bohl 2026'),
     'GJ 273':(10.3,6.2,'Bohl 2026'),'Ross 128':(7.3,3.3,'Bohl 2026'),'Wolf 1069':(9.0,2.0,'Kossakowski 2023, 7-11 Gyr')}
FLARE={'Proxima Cen':.05,'TRAPPIST-1':.05,   # frequent flares observed in spite of rotation
       'Gl 725 B':.5}                        # catalogued flare star, but slow rotator
NO_H2={'LHS 1140 b'}                        # JWST excludes a hydrogen envelope; radius cut not applied
def rows():
    out=[]
    for r in csv.DictReader(open(SRC)):
        T,a,L=num(r['st_teff']),num(r['pl_orbsmax']),num(r['st_lum'])
        if T is None or not 2500<=T<=7200: continue
        if L is not None and a: L=10**L; s=L/a**2
        else:
            R=num(r['st_rad'])
            if R is None or not a: 
                if num(r['pl_insol']) is None or R is None: continue
                L=R**2*(T/5772)**4; s=num(r['pl_insol'])
            else: L=R**2*(T/5772)**4; s=L/a**2
        tr=r['tran_flag']=='1'; rad,m=num(r['pl_rade']),num(r['pl_bmasse'])
        if tr and (rad is None or rad>1.8): continue
        if not tr and (m is None or m>5): continue
        if not S('EM',T)<=s<=S('RV',T): continue
        if tr:
            R=rad
            M=m if (m and r['pl_bmasselim']=='0' and r['pl_bmassprov'] in('Mass','Msin(i)/sin(i)')) else (rad/1.008)**(1/0.279)
            if m and r['pl_bmasselim']=='1': M=min(M,m)          # never heavier than a published upper limit
            M=min(M,10)
        else:
            M=m*(1.155 if r['pl_bmassprov']=='Msini' else 1); R=1.008*M**0.279
        # archive luminosity must agree with radius + temperature to 0.3 dex, else input is unusable
        rs=num(r['st_rad']); bad=bool(rs) and abs(math.log10(L/(rs**2*(T/5772)**4)))>.3
        d=num(r['sy_dist']); plx=num(r['sy_plx'])
        if plx and abs(1000/plx/d-1)>.03: d=1000/plx          # archive distance wrong for Gl 725 B, GJ 273, Kepler-1512
        out.append(dict(bad=bad,n=r['pl_name'],h=r['hostname'],T=T,L=L,s=s,M=M,R=R,tr=tr,a=a,ms=num(r['st_mass']) or 0.3,
            age=(num(r['st_age']),num(r['st_ageerr1']),num(r['st_ageerr2']),r['st_agelim']),rot=num(r['st_rotp']),
            d=d,dec=num(r['dec']),con=r['pl_controv_flag']=='1'))
    sun=dict(bad=False,h='Sun',T=5772,L=1.0,tr=True,ms=1.0,age=(4.57,.01,-.01,'0'),rot=25.4,d=None,dec=None,con=False)
    out+= [dict(sun,n='*Earth',s=1.0,M=1,R=1,a=1),dict(sun,n='*Venus',s=1.91,M=.815,R=.95,a=.723),dict(sun,n='*Mars',s=.431,M=.107,R=.532,a=1.524)]
    return out
BASE=dict(opt=.5,tage=4.0,unk=.7,ro=.5,xuv=3.1,k=6.9e-4,sig=.5,mcut=4.0,rcut=1.6,lhs=.7)
def p_age(p,c):
    t=c['tage']
    if p['h'] in AGE: mu,sg,_=AGE[p['h']]; up=lo=sg
    else:
        mu,e1,e2,lim=p['age']
        if mu is None: return c['unk']
        if lim=='-1': return 1. if mu>=t else (12-t)/(12-mu)     # lower limit: flat up to 12 Gyr
        up=e1 or 2.; lo=abs(e2 or 2.)
    f=lambda x:phi((x-mu)/(up if x>mu else lo))
    return (f(13.8)-f(t))/(f(13.8)-f(0))
def p_quiet(p,c):
    if p['h'] in FLARE: return FLARE[p['h']]
    if p['rot'] is None: return .6 if p['T']<4000 else .8
    tau=10**(2.33-1.50*p['ms']+.31*p['ms']**2) if p['ms']<1.3 else 12
    return 1/(1+math.exp(-(p['rot']/tau-c['ro'])/.12))
def margin(p,c):
    v=11.186*math.sqrt(p['M']/p['R']); I=p['s']*p['L']**-.6*(c['xuv'] if p['ms']<.35 else 1)
    return math.log10(c['k']*v**4/I)
def score(p,c):
    if not S('EM',p['T'])<=p['s']<=S('RV',p['T']): w=0.
    else: w=1. if S('MG',p['T'])<=p['s']<=S('RG',p['T']) else c['opt']
    if p['n'] in NO_H2: so=c['lhs']
    elif p['tr']: so=phi((c['rcut']-p['R'])/.1)
    else: so=phi((c['mcut']-p['M'])/1.)
    g=(w,p_age(p,c),p_quiet(p,c),phi(margin(p,c)/c['sig']),so)
    return math.prod(g),g
def reach(p):
    if p['d'] is None: return '-'
    th=1000*p['a']/p['d']; con=0.3*(p['R']*4.2635e-5/p['a'])**2/math.pi
    o=[]
    if p['tr'] and p['d']<20: o.append('transit (JWST now)')
    if th>=8 and con>=1e-8:                                   # 2 lambda/D at 760 nm on 39 m
        o.append('ELT' if p['dec']<25 else 'ELT, low in sky' if p['dec']<35 else 'needs a northern 30 m')
    return ' + '.join(o) or ('too close to star' if p['d']<15 else 'too far')
def main():
    P=rows(); ctl=[p for p in P if p['n'][0]=='*']; X=[p for p in P if p['n'][0]!='*']; D=[p for p in X if p['con'] or p['bad']]; X=[p for p in X if not(p['con'] or p['bad'])]
    random.seed(19); N=20000; top={p['n']:0 for p in X}; first=dict(top)
    for _ in range(N):
        c=dict(opt=random.uniform(.2,.8),tage=random.uniform(3,5),unk=random.uniform(.4,.9),ro=random.uniform(.3,.8),
               xuv=10**random.uniform(0,1),k=6.9e-4*10**random.gauss(0,.3),sig=random.uniform(.3,.8),mcut=random.uniform(2,6),
               rcut=random.uniform(1.5,1.8),lhs=random.uniform(.3,1.))
        o=sorted(X,key=lambda p:-score(p,c)[0]); first[o[0]['n']]+=1
        for p in o[:5]: top[p['n']]+=1
    print(f'{len(X)+len(D)} small planets in the wide zone, {len(D)} set aside (disputed planet or inconsistent star data), {len(X)} ranked; {N} Monte Carlo runs')
    h=f"{'#':>2} {'planet':20}{'ly':>7} {'score':>6} | {'warm':>4} {'old':>4} {'quiet':>5} {'air':>4} {'solid':>5} | {'mrg':>5} {'top5%':>5} {'1st%':>5}  reach"
    print(h)
    for i,p in enumerate(sorted(X,key=lambda p:-score(p,BASE)[0]),1):
        s,g=score(p,BASE); print(f"{i:2} {p['n']:20}{p['d']*3.2616:7.1f} {s:6.3f} | {g[0]:4.1f} {g[1]:4.2f} {g[2]:5.2f} {g[3]:4.2f} {g[4]:5.2f} | {margin(p,BASE):5.2f} {100*top[p['n']]/N:5.0f} {100*first[p['n']]/N:5.0f}  {reach(p)}")
    print('controls (*) / set aside')
    for p in ctl+D:
        s,g=score(p,BASE); print(f"   {p['n']:20}{'':7} {s:6.3f} | {g[0]:4.1f} {g[1]:4.2f} {g[2]:5.2f} {g[3]:4.2f} {g[4]:5.2f} | {margin(p,BASE):5.2f}")
if __name__=='__main__': main()
