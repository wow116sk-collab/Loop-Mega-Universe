#!/usr/bin/env python3
"""Does the ladder (author's rule of 26 December 2026) fit the galaxies that are really there?  Eight tests, each with what would have broken it.
Rule, asked in this order: a hole in the middle? no -> L4.  A bare hole, nobody pulls? -> L1.  Being torn apart by another? -> L3.  Has it eaten? yes -> L2, no -> L3.
1  Every answer gives one rung and only one.   2  Every known kind of galaxy finds a place; where it does not, say what is missing.   3  Grown galaxies near us: seen to have eaten?
4  Giants that never ate must be very rare.   5  Early galaxies: how long is one a child?   6  All heads counted, the tiny ones too.
7  When is the last hole of our own group alone, with a steady and with a fading push?   8  With --tex FILE: does every old sentence that says otherwise carry a note?
Sources: stars per galaxy Baldry et al. 2012; leftovers of meals seen Sola et al. 2025 (19,387 galaxies); faint halos of eight spirals Merritt et al. 2016, M101 again Jang et al. 2020; no classical bulge in 11 of 19
Kormendy et al. 2010; relics Ferre-Mateu et al. 2017 (lower limit), Quilis & Trujillo 2013 (models); early mergers Duan et al. 2025; small companions of our galaxy Newton et al. 2018, Drlica-Wagner et al. 2020.
A hole with no meal known stands on L3, as in the table of Part I: "none seen" is not "none".  Standard library only."""
import math, itertools, sys
def rung(hole, ate, torn, bare):
    if hole == 0: return 'L4'
    if hole == '?': return '?'
    if bare: return 'L1'
    if torn: return 'L3'
    return {1: 'L2', 0: 'L3', '?': '?'}[ate]
print('1. ONE RUNG FOR EVERY ANSWER')
out = {}
for h, a, t, b in itertools.product((0, 1), repeat=4):
    if b and (t or not h): continue                              # a bare hole is a hole, and "nobody pulls" excludes being torn
    out.setdefault(rung(h, a, t, b), []).append((h, a, t, b))
n = sum(map(len, out.values())); print(f'   {n} possible answers, each on one rung: '+', '.join(f'{k} {len(v)}' for k, v in sorted(out.items())))
print('2. EVERY KIND')
K = [('spiral like ours', 1, 1, 0, 0), ('spiral with a hole and no sign of a meal (Simmons 2012, 2017)', 1, 0, 0, 0), ('spiral without a hole (M33)', 0, 1, 0, 0), ('giant spiral, hole not found (M101)', '?', 1, 0, 0),
 ('ordinary elliptical', 1, 1, 0, 0), ('giant in the middle of a cluster (M87)', 1, 1, 0, 0), ('fossil group: ate all its great neighbours', 1, 1, 0, 0), ('compact relic (NGC 1277)', 1, 0, 0, 0),
 ('compact elliptical, torn (M32)', 1, '?', 1, 0), ('ultra-compact dwarf (M60-UCD1)', 1, '?', 1, 0), ('dwarf with a hole (RGG 118, NGC 4395)', 1, 0, 0, 0), ('Large Magellanic Cloud', 1, 1, 0, 0),
 ('dwarf rich in gas, no hole', 0, 0, 0, 0), ('dwarf without gas (Draco)', 0, 0, 0, 0), ('faintest dwarfs', 0, 0, 0, 0), ('starburst dwarf (Henize 2-10, hole contested)', 1, 0, 0, 0), ('ultra-diffuse, stuck (AGC 114905)', 0, 0, 0, 0),
 ('no dark matter (DF2, DF4)', 0, 0, 0, 0), ('dwarf of torn-off gas', 0, 0, 0, 0), ('gas cloud without stars', 0, 0, 0, 0), ('great pale spiral (Malin 1)', 1, 1, 0, 0), ('pair that is joining, the eater', 1, 1, 0, 0),
 ('pair that is joining, the eaten (M82 by M81)', 1, 1, 1, 0), ('just joined, stars burning out', 1, 1, 0, 0), ('stripped of its gas in a cluster, stars whole', 1, 1, 0, 0), ('radio giant (Cygnus A)', 1, 1, 0, 0),
 ('quasar whose galaxy is not seen (TON 618)', 1, '?', 0, 0), ('little red dot, no meal known', 1, 0, 0, 0), ('early small galaxy, hole not known', '?', '?', 0, 0), ('giant that lost its hole (Abell 2261, candidate)', 0, 1, 0, 0),
 ('hole that wanders in a halo', 1, '?', 1, 0), ('hole thrown clear of everything', 1, '?', 0, 1)]
c = {}
for k in K: c.setdefault(rung(*k[1:]), []).append(k[0])
print(f'   {len(K)} kinds: '+', '.join(f'{r} {len(v)}' for r, v in sorted(c.items()))); print('   no rung yet, because hole or meal is not known: '+'; '.join(c['?']))
Ms, p1, a1, p2, a2 = 10**10.66, 3.96e-3, -.35, .79e-3, -1.47
phi = lambda M: math.exp(-M/Ms)*(p1*(M/Ms)**a1+p2*(M/Ms)**a2)/Ms
def num(lo, hi, m=4000):
    h = math.log(hi/lo)/m; return sum(phi(x)*x*h for x in (lo*math.exp((i+.5)*h) for i in range(m)))
def wilson(k, n, z=1.96):
    p = k/n; d = 1+z*z/n; q = z*math.sqrt(p*(1-p)/n+z*z/4/n/n); return (p+z*z/2/n-q)/d, (p+z*z/2/n+q)/d
print('3. GROWN GALAXIES NEAR US: SEEN TO HAVE EATEN?')
print('   leftovers seen in ordinary deep pictures: 11.9% of 19,387; 2.4% at 1e8 Suns of stars, 36.5% at 5e11 (a lower limit: they fade)')
for k in (5, 6):
    a, b = wilson(k, 8); print(f'   very deep pictures of eight spirals: {k} of 8 = {100*k/8:.0f}% (95%: {100*a:.0f} to {100*b:.0f}%)'+(' with M101, found later' if k == 6 else ''))
a, b = wilson(11, 19); print(f'   no bulge built by a great meal: 11 of 19 great galaxies within 26 million light-years = {100*11/19:.0f}% ({100*a:.0f} to {100*b:.0f}%); ours is one of them and has eaten at least five')
print(f'   so if only great meals counted, at most {19-11} of 19 = {100*8/19:.0f}% could be shown to be L2: "most are L2" needs the small meals to count (the runs of Part I, great meals only: 45% in the field)')
print('4. GIANTS THAT NEVER ATE'); N11 = num(1e11, 10**12.5)
print(f'   galaxies over 1e11 Suns of stars: {N11:.1e} per cubic Mpc; relics found: at least 6e-7, that is {100*6e-7/N11:.2f}% of them; models: 1.2e-6, {100*1.2e-6/N11:.2f}% -> L3 giants are rare, as the rule needs')
print('5. HOW LONG IS ONE A CHILD?'); R = 6.
print(f'   {R:.0f} great meals per billion years at z = 6 to 11.5: mean wait {1000/R:.0f} million years; still without a meal after 100, 300, 500 million: '+', '.join(f'{100*math.exp(-R*t):.0f}%' for t in (.1, .3, .5))+'; stars per galaxy times 2.8 by meals alone from z = 10.5 to 5')
print('6. ALL HEADS'); n8 = num(1e8, 10**12.5)
for lo in (1e7, 1e6, 1e5): print(f'   down to {lo:.0e} Suns of stars (the law of 2012 run on below 1e8: a guess): {100*num(1e10, 10**12.5)/num(lo, 10**12.5):.1f}% of heads are grown')
for s in (124, 270): print(f'   around our own galaxy: about {s} small companions to 1 great one; holes claimed in three (Large Magellanic Cloud, Segue 1, Leo I) -> {100*(s-3)/(s+1):.0f}% L4 by heads, if the others have none')
print('7. WHEN IS OUR LAST HOLE ALONE?  (dates from next_meals_check.py, the Supplement and link 2 of S4)')
gone, virgo, stray, life = 3.8e10, (3e14, 2e16, 3e19), 1e24, 2.1e67*(1.44e8)**3
print(f'   steady push: strays in after {stray:.0e} yr, then alone; it lasts {life:.0e} yr, so it is L1 for all but {stray/life:.0e} of its life')
print(f'   push that fades: Virgo is back after {virgo[1]:.0e} yr ({virgo[0]:.0e} to {virgo[2]:.0e}), {stray/virgo[2]:.0e} to {stray/virgo[0]:.0e} times sooner than the last stray falls in -> not alone then, L2 again')
print(f'   both ways the place has counted as U0 since {gone:.1e} yr, {virgo[0]/gone:.0e} times sooner at the least')
if '--tex' in sys.argv:
    t = open(sys.argv[sys.argv.index('--tex')+1], encoding='utf-8').read(); body = t[:t.index('% ===================== REVISION HISTORY')]
    print('8. OLD SENTENCES THAT SAY OTHERWISE: is there a note within 2,600 letters?'); bad = 0
    for what, old in (('one hole at the end', 'the endpoint is a single survivor'), ('L1 cannot be seen', 'is unobservable by construction.}'), ('one L1 to an island', 'L1\\sim M_*\\ln N'), ('alone for ever', 'Survivor isolated forever'), ('ours on L3', 'FIELD (Sgr A*'),
                      ('stuck-L4', 'it stalls near its seed (stuck-L4)'), ('most are L3', 'dominated by ordinary galaxy-centre (L3) holes'), ('most hosts give L3', 'n_{\\rm L3}/n_{\\rm L2}'), ('the four classes', 'shallow hosts $\\to$ stuck-L4'), ('the band of L1', '$M_{L1}$ & $10^{10}$'), ('only the survivor flashes', 'only the survivor in each island reaches the flash')):
        i = body.find(old); j = body[max(0, i-200):i+2600]; ok = i >= 0 and any(w in j for w in ('v3.37', 'V3.37', 'now L2', '26 December 2026', 'v3.32 note')); bad += not ok; print(f'   {"ok     " if ok else "MISSING"} {what}')
    print(f'   {bad} without a note')
