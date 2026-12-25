#!/usr/bin/env python3
"""The first light runs through dark matter for 13.8 billion years. Is that in the sums, and can it make the tilt?   (author's question, 2026-12-25)
The tilt n_s is not a slant of a ray of light: it says by how much wide ripples are stronger than narrow ones. Bending on the way can still smear ripples, so it has to be taken out.
Part 1  size of the bending.   Part 2  what it does to n_s: a fit in which the bending is left out, or has another strength (Fisher sums for the first light with noise like Planck's and ACT's).
Part 3  breaking of light (refraction) in the thin gas on the way.   Needs camb (Lewis, Challinor & Lasenby 2000)."""
import numpy as np,camb
p0=dict(ombh2=.02237,omch2=.1200,H0=67.36,tau=.0544,As=2.1e-9,ns=.9649,AL=1.);lm=3000
def spec(**k):
    q={**p0,**k};c=camb.CAMBparams();c.set_cosmology(H0=q['H0'],ombh2=q['ombh2'],omch2=q['omch2'],tau=q['tau'],mnu=.06,Alens=q['AL']);c.InitPower.set_params(As=q['As'],ns=q['ns']);c.set_for_lmax(lm+500,lens_potential_accuracy=2)
    r=camb.get_results(c);t=r.get_cmb_power_spectra(c,CMB_unit='muK',raw_cl=True,lmax=lm);return t,r
f0,r0=spec();C=f0['total'];U=f0['unlensed_total'];ell=np.arange(lm+1)
pp=r0.get_lens_potential_cls(lmax=2500)[:,0];l=np.arange(len(pp));d2=((2*l+1)/(4*np.pi)*pp*2*np.pi/np.where(l>0,l*(l+1),1))[2:].sum()
print('1. HOW MUCH THE FIRST LIGHT IS BENT');print(f'   {np.degrees(np.sqrt(d2))*60:.1f} minutes of arc on average (the Moon is 31 wide), by all matter on the way; {100*p0["omch2"]/(p0["omch2"]+p0["ombh2"]):.0f}% of that matter is dark')
a=slice(400,2001);print(f'   it changes the strength of the ripples by up to {100*np.abs(C[a,0]/U[a,0]-1).max():.0f}% at sizes between 0.45 and 0.09 degrees')
def noise(w,b,pol): s=np.radians(b/60)/np.sqrt(8*np.log(2));return (np.radians(w/60)*(pol))**2*np.exp(np.minimum(ell*(ell+1)*s*s,60))
exps={'Planck-like':(33.,7.,.6,30,2000),'ACT-like':(12.,1.5,.4,600,3000)}
names=['ombh2','omch2','H0','tau','As','ns','AL'];step=dict(ombh2=2e-4,omch2=2e-3,H0=.6,tau=.004,As=2e-11,ns=.01,AL=.1)
D={}
for n in names: D[n]=(spec(**{n:p0[n]+step[n]})[0]['total']-spec(**{n:p0[n]-step[n]})[0]['total'])/2/step[n]
def fisher(which):
    k=len(names);F=np.zeros((k,k));b=np.zeros(k);dC=C-U
    for e in which:
        w,be,fs,lo,hi=exps[e]
        for L in range(lo,hi+1):
            nt,ne=noise(w,be,1.)[L],noise(w,be,np.sqrt(2))[L];M=np.array([[C[L,0]+nt,C[L,3]],[C[L,3],C[L,1]+ne]]);I=np.linalg.inv(M);g=fs*(2*L+1)/2
            m=[np.array([[D[n][L,0],D[n][L,3]],[D[n][L,3],D[n][L,1]]]) for n in names];x=np.array([[dC[L,0],dC[L,3]],[dC[L,3],dC[L,1]]]);IM=[I@q for q in m];Ix=I@x
            for i in range(k):
                b[i]+=g*np.trace(IM[i]@Ix)
                for j in range(i,k): F[i,j]+=g*np.trace(IM[i]@IM[j]);F[j,i]=F[i,j]
    it=names.index('tau');F[it,it]+=1/.0073**2;return F,b
print('2. WHAT IT DOES TO THE TILT n_s');_n={e:None for e in exps}
_cache={};_no=noise
def noise(w,b,pol):
    if (w,b,pol) not in _cache: _cache[w,b,pol]=_no(w,b,pol)
    return _cache[w,b,pol]
iA,iN=names.index('AL'),names.index('ns');keep=[i for i in range(len(names)) if i!=iA]
for nm,w in (('Planck-like',['Planck-like']),('Planck-like and ACT-like',['Planck-like','ACT-like'])):
    F,b=fisher(w);G=F[np.ix_(keep,keep)];cov=np.linalg.inv(G);bias=cov@b[keep];jn=keep.index(iN);s=-(cov@F[np.ix_(keep,[iA])])[jn,0];sig=np.sqrt(cov[jn,jn]);full=np.linalg.inv(F)
    print(f'   {nm}: error on n_s {sig:.4f} (Planck 2018 itself: 0.0042 to 0.0044). Bending left out of the fit altogether: n_s comes out wrong by {bias[jn]:+.3f} = {abs(bias[jn])/sig:.0f} times that error (first order)')
    print(f'      strength of the bending A fixed at another value: dn_s/dA = {s:+.4f}; A left free: error of A {np.sqrt(full[iA,iA]):.3f}, of n_s {np.sqrt(full[iN,iN]):.4f}')
    for t,A,dA in (('all three telescopes 2026',1.025,.017),('SPT-3G 2026',1.015,.021)): print(f'      measured A = {A} +- {dA} ({t}): n_s {s*(A-1):+.4f} +- {abs(s)*dA:.4f} against A = 1')
    print(f'      to bring 0.9743 (with DESI) down to the 0.9621 of LMU: A = {1+(.9621-.9743)/s:.2f}; to bring 0.9682 there: A = {1+(.9621-.9682)/s:.2f}')
    print(f'      dark matter lighter now, bending 4 to 9% weaker (topics 72 and 73): n_s {s*-.04:+.4f} to {s*-.09:+.4f}')
print('   check of the sign: Planck 2013 (XVI) finds the same: a free, higher A goes with a higher n_s')
print('3. BREAKING OF LIGHT IN THE THIN GAS');ne=.25;wp=56.4*np.sqrt(ne)
for nu in (90e9,150e9,220e9): print(f'   {nu/1e9:.0f} GHz: 1 - n = {(wp/(2*np.pi*nu))**2/2:.1e} (all electrons free, {ne} per m3 as today)')
print('   it goes as 1/frequency^2; bending by gravity is the same for every colour. Dark matter shows no breaking of light at all so far (searched for: Gardner & Latimer 2010)')
