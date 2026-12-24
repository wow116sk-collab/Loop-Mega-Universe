#!/usr/bin/env python3
"""Author, 2026-12-24 21:47: U0 is always ready for a birth; where some die, some are born. Say 10 die and 1 is born: it takes along
what 10 left, or 5, 6, 7, 8, and leaves the rest for others. Do the books close, and does what the dead leave reach the new pile?"""
import numpy as np
G=6.67430e-11;c=2.99792458e8;Ms=1.98847e30;yr=3.15576e7;ly=c*yr
M=4.82e23*Ms; R0=6.5e70*ly; rho=1e-207; places=2.8e89
print("1. every birth eats all that 10 dead left, and nothing smaller is ever born")
for k in (1,10,50,int(np.log10(places))): print(f"   after {k} rounds: 1 in 1e{k} left, each 1e{k} times heavier")
print(f"   the largest even patch a still U0 allows ({places:.1e} places) is down to one after {np.log10(places):.0f} rounds")
print("2. births of any size, the rest left for others: 20000 units of food, each birth eats 1 to 10 units, each death gives all back")
rng=np.random.default_rng(1)
def run(sizes,T=4000,F=20000,rate=0.002,catch=0.002):
    pool=F;alive=[];n=[];b=d=0
    for t in range(T):
        mask=rng.random(len(alive))<rate; back=sum(s for s,m in zip(alive,mask) if m); d1=int(mask.sum())
        alive=[s for s,m in zip(alive,mask) if not m]; pool+=back
        tries=rng.poisson(catch*pool/np.mean(sizes)); b1=0
        for _ in range(tries):
            s=int(rng.choice(sizes))
            if s<=pool: alive.append(s);pool-=s;b1+=1
        assert pool+sum(alive)==F
        if t>=T//2: b+=b1;d+=d1
        n.append(len(alive))
    return np.mean(n[T//2:]),b,d,np.mean(alive)
for nm,s in (("1 to 10",np.arange(1,11)),("always 10",np.array([10]))):
    a,b,d,m=run(s); print(f"   size {nm}: {a:.0f} alive on average, {b} births against {d} deaths in the second half, mean size {m:.1f}; stock never changes")
print("3. how far what a dead one leaves has gone by the time a pile has gathered (6.7e100 yr at the average density)")
T=6.7e100
for nm,v in (("light",c),("a star thrown out, 1000 km/s",1e6),("a slow cloud, 1 km/s",1e3),("1 m/s",1.)):
    d=v/c*T; d2=min(d,4.2e100); print(f"   {nm}: {d:.1e} ly, over {(d2/6.5e70)**3:.0e} places that each feed one U1")
print(f"   to stay in its own place at that density it must be slower than {np.sqrt(2*G*M/R0):.1e} m/s")
print("4. how close dead ones must lie for a new one to hold on to what they leave")
for N in (1,10):
    for nm,v in (("light",c),("1000 km/s",1e6),("1 km/s",1e3)):
        R=2*G*N*M/v**2; r=N*M/(4/3*np.pi*R**3); print(f"   {N} dead, {nm}: within {R/ly:.1e} ly, density {r:.1e} kg/m3 = {r/rho:.0e} times the average, falls together in {np.sqrt(3*np.pi/(32*G*r))/yr:.0e} yr")
print("5. holes give their light back over 2.1e100 yr, and it leaves at once")
tau=2.1e100
for N,R in ((10,1.5e12),(10,4.2e100)): print(f"   share of it still within {R:.1e} ly at any time: {min(1,R/tau):.0e}")
print("   so what 10 dead ones leave can feed a pile our size only as slow matter that never went into a hole")
for f in (.01,.1,.5): print(f"   if {100*f:g}% of the stock goes into holes each round, half of the slow stock is gone after {np.log(2)/-np.log1p(-f):.0f} rounds")
print("6. gathering time and speed: stuff moving at v holds together at the average density only in balls of v/c x 4.2e100 ly")
for v in (1e6,1e3,1.): R=v/c*4.2e100; print(f"   {v:.0e} m/s: {R:.1e} ly, food of {(R/6.5e70)**3:.0e} U1s our size")
