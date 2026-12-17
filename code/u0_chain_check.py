# u0_chain_check.py (numpy, scipy) - numbers for KEYWORD_LOG topic 35: a chain of universes as a chain reaction
import numpy as np
from scipy.optimize import brentq
# k = how many new sub-universes one sub-universe lights on average. Chain started by ONE first universe; number of children random (Poisson).
def dies(k):                                   # chance that the whole chain dies out: smallest root of q = exp(k(q-1)) (Watson & Galton 1875)
    return 1.0 if k<=1 else brentq(lambda q:np.exp(k*(q-1))-q,0,1-1e-9*max(1,1/(k-1)) if k>1.01 else 1-1e-6)
for k in (0.5,1.0,1.1,1.5,2,3,5): print("1. k=%.1f: the chain dies out with chance %.1f%%"%(k,100*dies(k)))
# direct check by simulation
rng=np.random.default_rng(1)
def sim(k,n=20000,cap=2000,gens=2000):
    dead=0
    for _ in range(n):
        x=1
        for _ in range(gens):
            x=rng.poisson(k*x)
            if x==0: dead+=1; break
            if x>cap: break
    return dead/n
for k in (1.5,2,3): print("   simulated k=%.1f: %.1f%%"%(k,100*sim(k)))
# 2. smallest chance per flash that keeps the chain going: p > 1/N, N = flashes that happen IN U0 per universe
#    Corrected twice on 2026-12-17. First version: holes of the visible part only. Second: all holes inside one universe (5e28).
#    Both counted flashes inside the universe. Seen from a still U0 a universe gives back only the mass it took (topic 37), so the mass it took limits N.
FLASH=1.5                                      # grams in one last flash, the figure LMU uses
for took,n in ((8.2,"the least that can start one, 8.2 g"),(1e3,"1 kg")):      # an upper limit on N: mass that comes back as one hole gives one flash only
    N=took/FLASH; print("2. took %-45s at most %.2g flashes' worth of mass comes back, p must be above %.2g"%(n,N,1/N))
# 3. how long is one round at least? the first flashes come from the lightest holes
for M in (3,10,1e11): print("3. hole of %g Suns: %.1e yr = %.0e times the age of our universe"%(M,2.1e67*M**3,2.1e67*M**3/1.38e10))
# 4. can a pile sit still for ever? free-fall time sqrt(3 pi/(32 G rho))
G=6.674e-11; YR=3.15576e7
for rho,n in ((2.7e-27,"as thin as matter in space today"),(2e-207,"10^180 times thinner")): print("4. pile %s: falls together within %.1e yr"%(n,np.sqrt(3*np.pi/(32*G*rho))/YR))
