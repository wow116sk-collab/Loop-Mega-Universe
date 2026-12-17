# two_engines_check.py (numpy, scipy) - numbers for KEYWORD_LOG topic 32
# Picture: a first push that fades as matter thins, plus dark energy fed by the particles at a steady rate G per particle.
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
H0=67.66; Om=0.3111; Or=9.1e-5; OL=1-Om-Or; Ob=0.04897; tH=977.8/H0   # Planck 2018; Hubble time in Gyr
E=lambda z:np.sqrt(Om*(1+z)**3+Or*(1+z)**4+OL)
ago=lambda z:tH*quad(lambda x:1/((1+x)*E(x)),0,z)[0]
# "Without dark energy" = the same early universe (same matter and light, same start) with dark energy left out.
# It must be compared at the same AGE; at the same SIZE it is a different date. Corrected 2026-12-17: the first version printed the same-size figures as if they were same-date.
age=lambda a:tH*quad(lambda x:x/np.sqrt(Or+Om*x+OL*x**4),0,a)[0]      # age when the size is a (today 1), real universe
age0=lambda a:tH*quad(lambda x:x/np.sqrt(Or+Om*x),0,a)[0]             # the same without dark energy
H_no=lambda a:H0*np.sqrt(Om/a**3+Or/a**4)
print("1. expansion rate (km/s/Mpc), dark energy constant; age today %.2f Gyr"%age(1))
for T in (13,10,6.1,3,0):
    z=brentq(lambda x:ago(x)-T,0,30) if T else 0.; e=E(z); a=1/(1+z); t=age(a)
    b=brentq(lambda x:age0(x)-t,1e-4,3)
    print("   %4.1f Gyr ago z=%.2f age %.2f: rate %.1f | without dark energy, same date: %.1f (%.0f%%), size %.2f of the real one | at the same size: %.1f (%.0f%%), reached at age %.1f | dark energy share %.0f%%"%(T,z,t,H0*e,H_no(b),100*H_no(b)/(H0*e),b/a,H_no(a),100*H_no(a)/(H0*e),age0(a),100*OL/e**2))
print("   far future: rate levels off at %.1f ; speeding up began z=%.2f, %.1f Gyr ago ; equal shares z=%.2f, %.1f Gyr ago"%(H0*np.sqrt(OL),(2*OL/Om)**(1/3)-1,ago((2*OL/Om)**(1/3)-1),(OL/Om)**(1/3)-1,ago((OL/Om)**(1/3)-1)))
# 2. steady rate per particle: d(rho_X)/dt = G*rho_m ; G in units of H0, start at zs
def G(zs,Osrc):
    f=lambda u:np.exp(3*u)/E(np.exp(u)-1); I=sum(quad(f,a,b,limit=300)[0] for a,b in zip(np.linspace(0,np.log(1+zs),21)[:-1],np.linspace(0,np.log(1+zs),21)[1:]))
    return OL/(Osrc*I), I
for nm,O in (("all matter",Om),("ordinary matter only",Ob)):
    for zs in (1100,1e9):
        g,I=G(zs,O); t=ago(min(zs,1100)); made_now=g*O*1/OL   # per Hubble time today, share of dark energy
        print("2. %-21s from z=%-6.3g: each particle loses %.1e of its mass per year, %.1e in all since first light; new dark energy now %.1e of the total per Gyr"%(nm,zs,g/(tH*1e9),g*t/tH,made_now/tH))
# 3. Can new dark energy made FROM matter hold the expansion rate level? No: d(rho_m)/dt = -3H rho_m - G rho_m and d(rho_X)/dt = +G rho_m,
#    so the total falls by 3H rho_m whatever G is. Corrected 2026-12-17: the first version said that G = 3H (0.21 per Gyr) would do it.
def later(g,T):                                   # g = loss per Gyr, constant; expansion rate T Gyr from now, light left out
    f=lambda t,y:[-3*np.sqrt(y[0]+y[1])/tH*y[0]-g*y[0], g*y[0]]
    return H0*np.sqrt(sum(solve_ivp(f,(0,T),[Om,1-Om],rtol=1e-9,atol=1e-12).y[:,-1]))
for g in (0,3/tH,1.0):
    print("3. loss %.2f of the mass per Gyr: rate today %.2f, falling by %.3f per Gyr at this moment; in 1 Gyr %.2f, in 5 Gyr %.2f, in 50 Gyr %.2f"%(g,H0,(H0-later(g,1e-3))/1e-3,later(g,1),later(g,5),later(g,50)))
print("   holding it level would take new dark energy from OUTSIDE matter, worth %.2f of all matter per Gyr"%(3/tH))
# 4. matter eaten if the dark energy is made along with the stars (per comoving volume), corrected from topic 31
psi=lambda z:0.015*(1+z)**2.7/(1+((1+z)/2.9)**5.6)
tot=quad(lambda z:psi(z)*(1+z)**3/((1+z)*E(z)),0,20,limit=300)[0]
for z2 in (0,1,2,3):
    ate=OL/tot*quad(lambda z:psi(z)/((1+z)*E(z)),z2,20,limit=300)[0]
    print("4. with the stars, eaten by z=%d: %.0f%% of ordinary matter, or %.1f%% of all matter"%(z2,100*ate/Ob,100*ate/Om))

# 5. the loss per particle against lunar laser ranging: drift of G in atomic units = (-5.0 +- 9.6)e-15 per year (Biskupek, Mueller & Torre 2021)
for nm,O in (("all matter",Om),("ordinary matter only",Ob)):
    g=G(1100,O)[0]/(tH*1e9)
    for how,k in (("particles vanish (drift = -G)",1),("every mass shrinks, clocks too (drift = -2G)",2)):
        print("5. %-21s %-45s expected %.1fe-15 per year, %.1f sigma from the measurement"%(nm,how,-k*g*1e15,abs(-k*g*1e15+5.0)/9.6))
