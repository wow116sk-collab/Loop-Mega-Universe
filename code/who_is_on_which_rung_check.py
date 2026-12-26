#!/usr/bin/env python3
"""Are most galaxies on L2, as the author says (26 December 2026)?  A head count from published numbers.
How many of each weight: Baldry et al. 2012 (GAMA, stars, good from 1e8 to 10^11.5 Suns).
Share with a hole in the middle: Zou et al. 2025 (Chandra, 1,606 galaxies): 33% at 1e8-1e9, 66% at 1e9-1e10, over 93% at 1e11-1e12; between them 90% is taken.  Burke et al. 2025 find at least 90% at 1e8.
Share that has eaten, meals of at least 1 to 10 or 1 to 4, all of a galaxy's life; SIMULATIONS: dwarfs 45 to 70% (Deason, Wetzel & Garrison-Kimmel 2014); like ours and Andromeda 85% (Sotillo-Ramos et al. 2022);
in between and above, taken: 70 to 85% at 1e9-1e10, 85 to 100% at 1e10-1e11, 100% above.  Smaller meals would only raise these.
Rule: no hole L4; hole and no meal L3; hole and a meal L2.  Being eaten right now (L3) and alone for good (L1) are left out.  Whether hole and meals go together is not known: taken as independent.  Standard library only."""
import math
Ms, p1, a1, p2, a2 = 10**10.66, 3.96e-3, -.35, .79e-3, -1.47
phi = lambda M: math.exp(-M/Ms)*(p1*(M/Ms)**a1+p2*(M/Ms)**a2)/Ms
def integ(lo, hi, w, n=4000):
    h = (math.log(hi)-math.log(lo))/n; return sum(w(m)*m*h for m in (math.exp(math.log(lo)+(i+.5)*h) for i in range(n)))
bins = [(1e8, 1e9), (1e9, 1e10), (1e10, 1e11), (1e11, 10**12.5)]
occ = {'holes after Zou 2025': (.33, .66, .90, .96), 'holes after Burke 2025': (.90, .95, .97, 1.)}
ate = {'few meals': (.45, .70, .85, 1.), 'many meals': (.70, .85, 1., 1.)}
num = [integ(a, b, phi) for a, b in bins]; mass = [integ(a, b, lambda m: phi(m)*m) for a, b in bins]
print('share of all galaxies over 1e8 Suns of stars, by number: '+', '.join(f'{a:.0e}+ {100*x/sum(num):.0f}%' for (a, b), x in zip(bins, num)))
print('                                             by weight: '+', '.join(f'{a:.0e}+ {100*x/sum(mass):.0f}%' for (a, b), x in zip(bins, mass)))
def share(w, o, e, k=0):
    T = sum(w[k:]); return [100*sum(x*f for x, f in zip(w[k:], g))/T for g in ([1-q for q in o[k:]], [q*(1-r) for q, r in zip(o[k:], e[k:])], [q*r for q, r in zip(o[k:], e[k:])])]
for on, o in occ.items():
    for en, e in ate.items():
        print(f'{on}, {en}:')
        for t, w, k in (('all, by number', num, 0), ('all, by weight of stars', mass, 0), ('grown galaxies (1e10 and up), by number', num, 2)):
            s = share(w, o, e, k); print(f'   {t:42s} L4 {s[0]:3.0f}%  L3 {s[1]:3.0f}%  L2 {s[2]:3.0f}%')
