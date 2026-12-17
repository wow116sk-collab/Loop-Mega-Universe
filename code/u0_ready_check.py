# u0_ready_check.py (numpy) - numbers for KEYWORD_LOG topic 38: what is not ready waits, what is ready goes first
import numpy as np
hb=1.054572e-34; c=2.99792e8; G=6.6743e-11; kB=1.380649e-23; MS=1.989e30; YR=3.15576e7
T=lambda M:hb*c**3/(8*np.pi*G*M*kB); life=lambda M:2.1e67*(M/MS)**3*YR            # K; seconds
# 1. the thing in U0 that ripens by itself: a black hole heats up as it shrinks
for M,n in ((10*MS,"10 Suns, at birth"),(1e12,"a small mountain, 1e12 kg"),(2.3e5,"230 tonnes"),(1.5e-3,"1.5 g, the last flash")):
    print("1. %-28s %.1e K, time left %.1e s = %.1e yr"%(n,T(M),life(M),life(M)/YR))
print("   share of its life spent colder than 1 K: all but 1 part in %.0e"%(1/((T(10*MS)/1.)**3)))
# 2. only the average counts: 18.3% for every pile, or 1 pile in 5.46 ready and the rest not ready at all - same births, chain simulated
rng=np.random.default_rng(2)
def chain(draw,n=4000,start=20,rounds=60,cap=4000):      # 5.5 -> 6 flashes per universe; draw(size) gives the chance each flash meets
    alive=0
    for _ in range(n//10):
        x=start
        for _ in range(rounds):
            if x==0 or x>cap: break
            x=int((rng.random(6*x)<draw(6*x)).sum())
        alive+=x>0
    return alive/(n//10)
p=0.2
print("2. after 60 rounds, chains still going: every pile alike %.0f%% ; 1 in 5 ready, 4 in 5 not at all %.0f%%"%(100*chain(lambda s:np.full(s,p)),100*chain(lambda s:(rng.random(s)<p)*1.0)))
# 3. waiting: share of piles that have caught after n flashes, when the chance stays 1% and when it climbs by 1% with every flash waited
for n in (5,20,50):
    print("3. after %2d flashes nearby: chance stays 1%%: %.0f%% have caught; chance grows 1%% each time: %.0f%%"%(n,100*(1-.99**n),100*(1-np.prod(1-np.minimum(.01*np.arange(1,n+1),1)))))
