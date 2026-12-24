#!/usr/bin/env python3
"""Everything was packed dark stuff first; it broke up; what caught fire became mass, what did not spread out and is the dark matter?   (author, 2026-12-25)
Part 1  the dark age before the burst, with the numbers of the V3.35 chain (lmu_chain.py: field mass 1.63e13 GeV, plateau 8.29e15 GeV, burst at 1e11 GeV).
Part 2  how large the unlit part was at the burst, beside what became ordinary matter.
Part 3  what is measured about its weight, its evenness and how early it had to be slow.
Part 4  what the unlit grains would be like today.     Part 5  price of letting field A set the mass of so heavy a grain, and whether very light grains would do instead."""
import numpy as np
from scipy.integrate import quad
MP=2.435e18;GeVs=6.582e-25;GeVcm=1.973e-14;GeVg=1.783e-24;T0=2.7255*8.617e-14;h=.6736;wc,dwc,wb,dwb=.1200,.0012,.02237,.00015   # GeV; Planck 2018
m,V14,Tb,g=1.63e13,8.29e15,1e11,106.75
rb=np.pi**2/30*g*Tb**4
V0=V14**4;s6=np.sqrt(6);f=np.linspace(.05,3,200001);V=np.tanh(f/s6)**2;eps=.5*(np.gradient(V,f)/V)**2;fe=f[np.where(eps>1)[0][-1]];rend=1.5*V0*np.tanh(fe/s6)**2
N=np.log(rend/rb)/3;H=lambda r:np.sqrt(r/3)/MP
print('1. DARK AGE BEFORE THE BURST: once the plateau ends the field swings, and swinging it weighs like cold matter without pressure (Turner 1983)')
print(f'   from {rend**.25:.1e} GeV to the burst at {Tb:.0e} GeV: space widens {np.exp(N):.1e} times ({N:.1f} e-folds), from {2/3/H(rend)*GeVs:.0e} s to {2/3/H(rb)*GeVs:.0e} s. In that time all there is, is dark, cold and heavy')
print(f'   an unlit part that existed before the plateau is thinned by exp(-3 x 52.3) = {np.exp(-3*52.3):.0e}: so the break-up into lit and unlit has to come after the widening, at the burst')
print('2. HOW MUCH DID NOT CATCH')
s0=2*np.pi**2/45*3.91*T0**3;cm=GeVcm**3;rhoc=wc*1.0538e-5*cm;rhob=wb*1.0538e-5*cm          # GeV^4; critical density 1.0538e-5 h^2 GeV/cm3
for T in (Tb,1e6,5e-3):
    gg=106.75 if T>200 else 10.75;sT=2*np.pi**2/45*gg*T**3;r=np.pi**2/30*gg*T**4;print(f'   burst at {T:.0e} GeV: unlit 1 part in {r/(rhoc/s0*sT):.1e} of all energy; what became ordinary matter 1 part in {r/(rhob/s0*sT):.1e}')
eta=273.9e-10*wb;print(f'   of the lit part nearly all is light: one particle of ordinary matter per {1/eta:.2e} of light (measured)')
print('   why so little grows to so much: light loses energy as space widens, matter does not')
R=wc/wb;dR=R*np.hypot(dwc/wc,dwb/wb);print(f'   weight today: unlit / ordinary = {R:.2f} +- {dR:.2f} (Planck 2018). Nothing here gives that number; it is put in')
print(f'   if each particle of ordinary matter had left one unlit grain behind, a grain would weigh {R*.9383:.1f} GeV (the idea of asymmetric dark matter)')
print('3. WHAT IS MEASURED')
print(f'   evenness: the ratio unlit / light is the same from place to place to {np.sqrt(5.30e-11):.1e} (95%, Planck, flat spectrum: power below 5.30e-11, arXiv:2606.11312), against ripples of {np.sqrt(2.1e-9):.1e} in everything together')
zt=5.5e6;wr=4.184e-5;t=quad(lambda a:1/(a*np.sqrt(wr/a**4+.1424/a**3)),0,1/(1+zt))[0]*9.778e9/1*365.25;print(f'   dark matter that was light-like before must be cold from 1+z = {zt:.1e} on: {t:.1f} days after the start (Das & Nadler 2021 say one week)')
print('   smallest grain allowed: 2.2e-21 eV (Zimmermann et al. 2025)')
print('4. THE GRAINS TODAY, if they are quanta of the field')
n=.4/m;print(f'   one weighs {m*GeVg:.1e} g; near the Sun (0.4 GeV/cm3) one in every {1/n*1e-6:.1e} m3, a cube {(1/n)**(1/3)/100:.0f} m wide; through a square metre {n*1e6*2.5e5*3.156e7:.1e} a year at 250 km/s')
print(f'   surplus: at the burst one quantum in {rb/(rhoc/s0*2*np.pi**2/45*g*Tb**3):.1e} is left without a partner')
print('5. PRICE')
k=.056;print(f'   A sets the mass with k = {k}: the grains then feed back on A. Rough size of the correction to the mass of A: k m^2/(4 pi M_P) = {k*m*m/(4*np.pi*MP):.0e} GeV; A needs {.8*2.133e-42*h:.0e} GeV: {k*m*m/(4*np.pi*MP)/(.8*2.133e-42*h):.0e} times too much unless something cancels it. A grain below {np.sqrt(.8*2.133e-42*h*4*np.pi*MP/k)*1e9:.0e} eV would need no cancelling')
Hi=1.61e13;ml=2.2e-21*1e-9;gl=3.36;To=np.sqrt(ml*MP/np.sqrt(np.pi**2*gl/90));ph=np.sqrt(2*rhoc/ml**2/(s0/(2*np.pi**2/45*3.91*To**3)))
print(f'   light grains instead (2.2e-21 eV and up): a light field that was there during the widening (H = {Hi:.1e} GeV) must sit at {ph:.1e} GeV to give the measured amount, and then jitters by itself with power {(Hi/np.pi/ph)**2:.0e}, allowed 5.3e-11: {(Hi/np.pi/ph)**2/5.3e-11:.0e} times too much. Heavier ones are worse')
ab=(3.91/g)**(1/3)*T0/Tb;print(f'   light grains thrown out by the burst with half the energy of a quantum: {m/2*ab*1e9:.1e} eV of motion is left today, so to be slow by 1+z = 5.5e6 they must weigh above {m/2*ab*5.5e6*1e6:.0f} keV')
