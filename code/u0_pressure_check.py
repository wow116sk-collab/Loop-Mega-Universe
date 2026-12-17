# u0_pressure_check.py (numpy, scipy) - numbers for KEYWORD_LOG topic 39: can pressure hold a pile until it catches?
import numpy as np
from scipy.integrate import solve_ivp
G=6.6743e-11; c=2.99792e8
# 1. pressure does raise the bar for a black hole: threshold over-density in an expanding background, Harada, Yoo & Kohri 2013
dc=lambda w:3*(1+w)/(5+3*w)*np.sin(np.pi*np.sqrt(w)/(1+3*w))**2
print("1. threshold: "+", ".join("%s %.2f"%(n,dc(w)) for w,n in ((1e-6,"no pressure"),(.01,"1% of the energy"),(.1,"10%"),(1/3,"light, 33%"),(1.,"stiffest, 100%"))))
# 2. how close to its own horizon can a ball of light sit, held by its pressure? Tolman-Oppenheimer-Volkoff with p = rho/3 (G=c=1), largest 2m/r
def f(x,y):                                    # x = ln r ; y = (m/r, 4 pi r^2 rho)
    u,v=y; w=1/3.; return [v-u, v*(2-(1+w)/w*(u+w*v)/(1-2*u))]
s=solve_ivp(f,(0,25),[1e-6/3,1e-6],rtol=1e-10,atol=1e-14,max_step=.01); X=2*s.y[0].max()
print("2. ball of light: fills at most %.3f of its horizon mass (Sorkin, Wald & Zhang 1981: 0.493)"%X)
# 3. mass that reaches the density of inflation (LMU: 1.1e84 kg/m3) while still held up, against the patch that can inflate (fills its own horizon, 1.0)
rho=1.1e84; patch=np.sqrt(3*c**6/(32*np.pi*G**3*rho))*1e3
print("3. patch that can inflate: %.1f g"%patch)
for x,n in ((X,"light"),(0.708,"stiffest matter allowed, sound as fast as light"),(8/9,"any ordinary pressure at all (Buchdahl 1959)")): print("   held by pressure, %-48s at most %.1f g = %.0f%% of it"%(n,patch*x**1.5,100*x**1.5))
# 4. weaker gravity in U0? both masses go as G^-3/2, so the share does not change
for g in (1,.1,.01): print("4. G x %.2f: patch %.3g g, light pile %.3g g, share %.0f%%"%(g,patch*g**-1.5,patch*(X**1.5)*g**-1.5,100*X**1.5))
# 5. what weighs: rho + 3p
print("5. weight per unit of energy: dust 1, light %g, pressure of minus one third %g, minus one %g"%(1+3/3.,1-3/3.,1-3.))
