# u0_pool_check.py (numpy) - numbers for KEYWORD_LOG topic 36: new universes drawing part of a shared, growing pile
import numpy as np
# 1. the author's example: old pile 100, ten universes die and leave 1 each; one new universe takes 50 of the old and the remains of 5
pile=100+10; take=50+5
print("1. pile %d, taken %d, left for later %d: the books close"%(pile,take,pile-take))
# 2. the same ratio kept up for ever, one birth for ten deaths: universes per volume after n rounds
print("2. one birth per ten deaths: "+", ".join("after %d rounds 1 in 10^%d"%(n,n) for n in (1,5,10)))
# 3. one first pile gives a finite number of universes after any finite number of rounds; infinitely many first piles give infinitely many at once
print("3. from ONE first pile, doubling each round: after 20 rounds %.0e, after 100 rounds %.0e - never infinite"%(2.**20,2.**100))
# 4. shared pile that keeps what is not used. Stock S per region, in units of what one universe holds; A universes alive, R = S - A in the pile.
#    Universes die one by one, at their own times, and give their share back; the flashes they leave catch more easily the bigger the pile:
#    births per death k = R/Rk, so Rk is the pile at which one death gives one birth.  [Hypo]  Same equations as an infection that can be caught again.
#    (A first version let all die in the same instant; that made the pile swing to empty and was wrong for universes that die at different times.)
def run(S,Rk,A0=10,T=60.,n=300,seed=0):           # T in lifetimes of one universe
    rng=np.random.default_rng(seed); A=np.full(n,A0); t=np.zeros(n); dt=0.01
    for _ in range(int(T/dt)):
        birth=rng.poisson(A*(S-A)/Rk*dt); death=rng.binomial(A,1-np.exp(-dt)); A=np.clip(A+birth-death,0,S)
    return A
for S,Rk in ((1000,100),(1000,700),(1000,2000)):
    A=run(S,Rk); on=A[A>0]
    print("4. all the stock is %.1f times the balance pile: %3.0f%% of regions still going after 60 lifetimes, with %4.0f alive (theory %d) and births per death %.2f"%(S/Rk,100*(A>0).mean(),on.mean() if len(on) else 0,max(0,S-Rk),((S-on.mean())/Rk) if len(on) else 0))
#    Part 4 assumes that every universe gives back ALL it took (the closed ledger of V3.31, Part III: in = out). The example in part 1 does not: 55 taken, 1 left.
#    4b. the same run with only a share f given back, stock 10 times the balance pile; the rest is lost to the pile for good.
def run_f(f,S=1000.,Rk=100.,A0=10,T=400.,n=100,seed=0):
    rng=np.random.default_rng(seed); A=np.full(n,A0); R=np.full(n,S-A0); dt=0.01; out=np.full(n,np.inf); peak=A.copy()
    for i in range(int(T/dt)):
        b=np.minimum(rng.poisson(A*R/Rk*dt),np.floor(R)).astype(int); d=rng.binomial(A,1-np.exp(-dt))
        A=A+b-d; R=R-b+f*d; peak=np.maximum(peak,A); out=np.where((A==0)&np.isinf(out),(i+1)*dt,out)
        if (A==0).all(): break
    return A,out
for f in (1.0,0.99,0.9,1/55):
    A,out=run_f(f); gone=(A==0).mean()
    print("4b. gives back %5.1f%% of what it took: regions still going after 400 lifetimes %3.0f%%%s"%(100*f,100*(1-gone),"" if gone<=.5 else ", half of them out within %.0f lifetimes"%np.median(out)))
# 5. a flash must happen close to the pile: energy of the last 1.5 g spread over a sphere
E=1.5e-3*2.998e8**2
for r,n in ((1.496e11,"1 AU"),(9.4607e15,"1 light-year")): print("5. flash of %.1e J at %s: %.0e J per m2"%(E,n,E/(4*np.pi*r**2)))
# 6. what a universe takes to start and what it makes, on the figures LMU uses
rho_m=0.3111*3*(67.66e3/3.0857e22)**2/(8*np.pi*6.674e-11); R=46.5e9*9.4607e15; M=rho_m*4/3*np.pi*R**3
print("6. start: ~8.2 g; matter in the part we see now: %.1e kg, i.e. %.0e times more"%(M,M/8.2e-3))
