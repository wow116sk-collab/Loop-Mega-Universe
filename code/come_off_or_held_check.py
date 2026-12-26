#!/usr/bin/env python3
"""As long as the head still pulls it, it does not slip in.  It gets into U0 only if no other dent of the space field disturbs it: they are subsets.
What is still stuck stays stuck; what has come off can dissolve and go in (author, 26 December 2026).  Held against numbers.
1  The rule on every nest of dents.   2  Does the birth step count only clumps that nobody holds?   3  What becomes of what is held?   4  Is there a place with no pull at all?   5  Is come off for good?
Sources: which clump a grain belongs to = the largest one that holds it: Bond, Cole, Efstathiou & Kaiser 1991; how many stay alone: Lacey & Cole 1993 (clumps_meet_how_often_check.py, part 2);
what a galaxy throws off and what its hole eats: Adams & Laughlin 1997 (1 to 10% of the stars fall in, the rest is thrown off, hole 1e9 to 1e10 Suns); life of a hole: Hawking 1974.  Standard library only."""
import itertools, math
G, C, HB, SUN, YR, LY = 6.6743e-11, 2.99792458e8, 1.054572e-34, 1.989e30, 3.156e7, 9.4607e15
life = lambda suns: 5120*math.pi*G**2*(suns*SUN)**3/(HB*C**4)/YR
print('1. NESTS OF DENTS, from the thing itself outward')
def where(nest, push):                                          # nest: what holds the thing, inside out; 'hole' = a dent with a hole in it, 'loose' = one without
    if push: return 'U1, the push is still on'
    return 'U1, held' if 'hole' in nest[1:] else 'U1 until it has dissolved' if nest[0] == 'hole' else 'U0'
for nest, what in ((('grain',), 'a grain that nobody holds'), (('grain', 'loose'), 'a grain in a loose clump that nobody holds'), (('grain', 'hole'), 'a grain in a galaxy with a hole'), (('grain', 'loose', 'hole'), 'a grain in a small clump in such a galaxy'),
                   (('hole',), 'a hole that nobody holds (L1)'), (('hole', 'hole'), 'a hole held by a bigger one')): print(f'   {what:46s} push gone: {where(nest, False)}')
n = [(k, where(('grain',)+k, False)) for r in range(4) for k in itertools.product(('loose', 'hole'), repeat=r)]
print(f'   all {len(n)} nests of up to three dents round a grain: {sum(w == "U0" for _, w in n)} in U0 (no hole anywhere above it), {sum(w != "U0" for _, w in n)} held; one hole anywhere above is enough')
print('2. WHAT THE BIRTH STEP COUNTS')
Md, fcl, pal, Mcl = 8e53, .025, .12, 1e6*SUN
print(f'   clumps of a million Suns: {100*fcl:.1f}% of the dark matter; still in nothing more than twice as heavy when ready (2e28 yr): {100*pal:.0f}% -> {Md*fcl*pal/Mcl:.0e} births')
print(f'   the other {100*(1-pal):.0f}% were never counted, so the rule takes nothing away; what is swallowed and comes off again later would only add')
print('3. WHAT IS HELD')
r, OL, H0 = 4.9e6*LY, .69, 67.4e3/3.0857e22
grp = r**3*OL*H0**2/G/SUN
print(f'   our group holds {grp:.1e} Suns within 4.9 million light-years; its two holes together 1.4e8, {1.44e8/grp:.0e} of it: it is not the hole that holds, it is all of it together')
for a, m in (('nothing more eaten (the figure used so far)', 1.44e8), ('1% of the stars eaten', 1e9), ('10% of the stars eaten', 1e10), ('all that the group holds eaten', grp)): print(f'   last hole if {a:44s} {m:.1e} Suns, gone after {life(m):.0e} yr')
print('   so 6e91 yr is the least; stars: 90 to 99% are thrown off within ~1e19 yr, before the rest falls in: that is how flowers come off')
print('4. NO PULL AT ALL?')
for d in (5e6, 5e7, 5e8): print(f'   pull of our group {d:.0e} light-years off: {G*grp*SUN/(d*LY)**2:.0e} m/s2, {G*grp*SUN/(d*LY)**2/9.8:.0e} of what we feel on the ground')
print('   never zero, so the line cannot be "no pull"; it is "held or not held": does it come back or not')
print('5. FOR GOOD?')
print('   in something more than twice as heavy: push that fades 46% after 1e11 yr, 83% after 1e24, 90% after 1e30; push that never ends 39%, ever')
print('   with a push that fades, most of what has come off is caught again unless it has gone in before')
