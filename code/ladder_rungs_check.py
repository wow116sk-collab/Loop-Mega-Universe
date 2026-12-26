#!/usr/bin/env python3
"""The rungs by the author's rule of 26 December 2026: no hole = L4; a hole that has not eaten, or is being eaten = L3; has eaten = L2; alone and pulled by nobody = L1, any size.
Part 1  what the four runs of Part I say about eating.  N is the column N_mrg of the table there; meals are taken to come at random (Poisson), so P(at least one) = 1 - exp(-N).
Part 2  masses on L3 and L2, to see that the rung does not follow the weight.
Part 3  how long an L1 lasts, by its size (Hawking 1974, light only, no feeding), and what that does to the last hole of the chain (C12).
Part 4  the disorder of many small L1s against one great one (Bekenstein 1973, Hawking 1974); today's sum is Egan & Lineweaver 2010.
Sources of masses: Sgr A* GRAVITY; RGG 118 Baldassare et al. 2015; NGC 4395 Woo et al. 2019, den Brok et al. 2015; M60-UCD1 Seth et al. 2014; NGC 1277 Walsh et al. 2016; M87 EHT 2019;
NGC 1600 Thomas et al. 2016; Holmberg 15A Mehrgan et al. 2019; Andromeda Bender et al. 2005.  Standard library only."""
import math
G, hb, c, Ms, yr, kB = 6.67430e-11, 1.054571817e-34, 2.99792458e8, 1.98847e30, 3.15576e7, 1.380649e-23
tau = lambda M: 5120*math.pi*G**2*(M*Ms)**3/(hb*c**4)/yr
S = lambda M: 4*math.pi*G*(M*Ms)**2/(hb*c)                       # in units of k

print('1. HAS IT EATEN? (runs of Part I)')
for name, N, real in (('field', .6, 'Sgr A*: has eaten, one meal of about 1 to 4 and at least four smaller ones -> L2'),
                      ('cluster', 5.9, 'M87: has eaten -> L2'),
                      ('isolated, massive', 0., 'NGC 1277: hardly any -> L3'),
                      ('dwarf', .1, 'NGC 4395: has a hole, no meal known -> L3')):
    p = 1-math.exp(-N); print(f'   {name:18s} N = {N:3.1f}: at least one meal {100*p:5.1f}% -> L2, none {100*(1-p):5.1f}% -> L3 | {real}')
N = .6; print(f'   the runs count meals of 1 to 4 (q = 0.25). Our galaxy has one of that size known: chance of one or more {100*(1-math.exp(-N)):.0f}%, of exactly one {100*N*math.exp(-N):.0f}%')

print('2. MASSES (Suns)')
L3 = {'NGC 4395, low': 1e4, 'RGG 118': 5e4, 'M60-UCD1': 2.1e7, 'NGC 1277': 4.9e9}
L2 = {'Sgr A*': 4.3e6, 'M87': 6.5e9, 'NGC 1600': 1.7e10, 'Holmberg 15A': 4.0e10}
print('   L3: '+', '.join(f'{k} {v:.2g}' for k, v in L3.items())); print('   L2: '+', '.join(f'{k} {v:.2g}' for k, v in L2.items()))
print(f'   the heaviest L3 here is {max(L3.values())/min(L2.values()):.0f} times as heavy as the lightest L2; both ranges share {min(L2.values()):.1e} to {max(L3.values()):.1e}')

print('3. HOW LONG AN L1 LASTS')
for name, M in (('a hole of ten Suns', 10.), ('RGG 118 size', 5e4), ('last one of our group (Sgr A* + Andromeda)', 4.3e6+1.4e8), ('low end of the band of Part V', 1e10), ('top of the band', 1e11)):
    print(f'   {name:44s} {M:8.2e} Suns: {tau(M):.1e} yr')
print('   the last end of the chain (C12) is set by the greatest alone; more and smaller L1s do not move it')

print('4. DISORDER')
one = S(1e11); g = S(4.3e6+1.4e8)
print(f'   one hole of 1e11 Suns {one:.2e} k; one like the last of our group {g:.2e} k: it takes {one/g:.1e} of them to equal it')
print(f'   holes in the part that we see, today: 3.1e104 k (Egan & Lineweaver 2010), already {3.1e104/1.0e90:.0e} times the light (1.0e90 k): "disorder never falls" does not hang on the size of the L1s')
print(f'   the fixed point of Part V (2.80e99 k) is {2.80e99/one:.2f} times the hole of 1e11 Suns: it was worked out for one hole in a whole island')
