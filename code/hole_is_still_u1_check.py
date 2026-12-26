#!/usr/bin/env python3
"""As long as it is a black hole it still presses the space field, so it is still U1; it gets into U0 only once it has dissolved into grains or energy
(author, 26 December 2026; the same on 1 November and 24 December).  Held against numbers.
1  How hard does a hole press, against everything that is loose?   2  Does what is loose press too?   3  Does a hole dissolve into psi or into energy?
4  How long does U1 last then?   5  Does the next birth have to wait for the last hole?   6  Do the holes inside outlive the mouth that U0 sees?
Depth of the dent = G M / (r c^2); the edge of a hole that does not turn is 0.5 (Schwarzschild 1916).  Life 5120 pi G^2 M^3 / (hbar c^4), heat hbar c^3 / (8 pi G M k) (Hawking 1974).
psi = 5.03 GeV, pile 8.0e25 kg, clump ready after 2e28 years: the chain of V3.36.  Standard library only."""
import math
G, C, HB, SUN, YR, GEV = 6.6743e-11, 2.99792458e8, 1.054572e-34, 1.989e30, 3.156e7, 1.602177e-10
LY = C*YR
life = lambda kg: 5120*math.pi*G**2*kg**3/(HB*C**4)/YR
heat = lambda kg: HB*C**3/(8*math.pi*G*kg)/GEV                  # in GeV
dent = lambda kg, r: G*kg/(r*C*C)
ours, top, pile, psi = 1.44e8*SUN, 1e11*SUN, 8.0e25, 5.03
print('1. HOW DEEP IS THE DENT?')
gal = (2.2e5/C)**2
print(f'   at the edge of any hole 0.5, light or heavy; our whole galaxy, from its turning at 220 km/s: {gal:.1e}; a dead star of 0.6 Suns {dent(.6*SUN, 8.8e6):.0e}; the Earth {dent(5.972e24, 6.371e6):.0e}')
print(f'   the edge of a hole presses {0.5/gal:.0e} times as hard as all that our galaxy holds together')
rg = G*ours/C/C
print(f'   it has no outer rim: the dent of our last hole is still {gal:.0e} deep {rg/gal/LY:.0f} light-years out; it thins as 1/distance and never ends')
print('2. DOES WHAT IS LOOSE PRESS TOO?')
end = life(ours)
print(f'   yes, all energy does (Einstein 1915). The same energy as light, spread over the {end:.0e} light-years it has run by the time our hole is gone: {rg/(end*LY):.0e}. Never zero, but on its way there')
print('3. INTO PSI OR INTO ENERGY?')
m1 = HB*C**3/(8*math.pi*G*1.0*GEV)
print(f'   heat of our last hole {heat(ours):.0e} GeV against the {psi} GeV that one psi weighs: too cold by {psi/heat(ours):.0e}')
print(f'   it is hot enough (over 1 GeV) only for its last {m1:.0e} kg, {m1/ours:.0e} of what it weighed -> energy, not psi; the psi in U0 are the grains that no hole ate')
print('4. HOW LONG DOES U1 LAST?')
print(f'   push gone after 3.8e10 yr; the last hole of our group after {end:.0e}, the heaviest ({top/SUN:.0e} Suns) after {life(top):.0e}: {life(top)/3.8e10:.0e} times later than the file had it')
print('5. DOES THE NEXT BIRTH HAVE TO WAIT?')
print(f'   a clump of loose psi is ready after 2e28 yr, when even a hole of 3 Suns has {life(3*SUN):.0e} yr to go. If all of U1 had to be gone first, births would wait {life(top)/2e28:.0e} times longer')
print('   the rule goes by the thing (hole: no; psi or energy: yes), so a loose clump need not wait')
print('6. THE MOUTH AND THE HOLES INSIDE')
print(f'   the hole that U0 sees at our birth lasts ~{life(pile):.0e} yr; inside, a hole outlives it if it weighs more than {pile/SUN:.0e} Suns, so every hole made by a star does, the heaviest {life(top)/life(pile):.0e} times')
print('   so these last holes cannot go back through the mouth: they dissolve where they are, and only the inside itself can be the U0 they go into (open question 7 of the front part)')
