#!/usr/bin/env python3
"""Topic 94: what does the loop ask of the life of the hole?  (author's question, 25 December 2026)
Two lives are in print for the 13-Earth hole of C5: T3 ~ M^3, it fades as light (Hawking 1974); T2 ~ M^2, dust turns round inside and comes back out of the same mouth
(Husain, Kelly, Santacruz & Wilson-Ewing 2022; disputed: Fazzini, Rovelli & Soltani 2023 find no shock, only a jump of the clock used).  Each condition is held against both.  Instant; stands alone."""
from math import pi,log,sqrt
G,c,hb,kB,yr,Ms,ME=6.6743e-11,2.99792e8,1.054572e-34,1.380649e-23,3.15576e7,1.98847e30,5.972e24
mp,tp=2.176434e-8,5.391247e-44;P=print
T3=lambda M:5120*pi*G*G*M**3/(hb*c**4)/yr
gam=.2375;sD=sqrt(4*sqrt(3)*pi*gam);T2=lambda M:8*pi/3/(gam*sD)*(M/mp)**2*tp/yr                     # 2 pi R_S^2/(3 gamma sqrt(Delta))
M=7.96e25;w=4*G*M/c**2;P(f'the hole of C5: {M:.2e} kg = {M/ME:.1f} Earths, {100*w:.0f} cm across; T2 = {T2(M):.1e} years, T3 = {T3(M):.1e} years')
H=1.61e13/6.582e-25;tf=1/sqrt(24*pi*G*2.1e96)
P('1. THE INSIDE HAS TO BE DONE BEFORE THE HOLE GOES');t=6e8/H;P(f'   flip {tf:.0e} s, longest plateau of the chain (6e8 e-folds) {t:.1e} s by the clock inside; T2 is {T2(M)*yr/t:.0e} times that, T3 {T3(M)*yr/t:.0e} times')
P('2. THE ZONE HAS TO LIE IN ROOM OF ITS OWN, BEHIND THE MOUTH');n=log(w/(c/H));P(f'   one patch (c/H = {c/H:.1e} m) is wider than the mouth after {n:.0f} e-folds; the chain has 10,000 or more. So it cannot come back out, and outside only the weight of the pile is felt (Blau, Guendelman & Guth 1987)\n   T3: passes. T2: FAILS, for it is the life of a hole whose contents do come back out of the same mouth')
P(f'3. IT HAS TO END, AND GIVE ALL OF IT BACK\n   in {M*c*c:.1e} J, out the same with either life; both are finite')
S1=2.5*M/(5.03*1.78266e-27);S2=4*pi*G*M*M/(hb*c);P(f'4. DISORDER MUST NOT FALL\n   pile {S1:.0e} k, its hole {S2:.0e} (as counted in C12). T3: passes, its light carries at least that of the hole (Bekenstein 1973, 1974; Zurek 1982). T2: FAILS if the hole counts, for the grains carry {S1:.0e} again, {S2/S1:.0e} times less')
P('5. IT MUST NOT CLASH WITH WHAT IS SEEN');age=13.8e9;P(f'   a hole of 5 Suns lives {T2(5*Ms):.0e} (T2) or {T3(5*Ms):.0e} years (T3), the sky is {age:.1e} years old. By T2 holes of {M*sqrt(age/T2(M)):.0e} kg, {1e6*4*G*M*sqrt(age/T2(M))/c**2:.0f} micrometres across, would be opening now; none is known')
P('6. WHAT IS NOT ASKED');P(f'   the next clump is ready after 2e28 years whichever life holds; by T2 the hole is open again {2e28/T2(M):.0e} times sooner than its clump could feed it, so it would not swell first; the pile could then fall in anew')
