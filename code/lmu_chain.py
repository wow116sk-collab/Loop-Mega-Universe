#!/usr/bin/env python3
"""One round of the loop as one chain of formulas: what a link gives is what the next one takes. Every link prints: formula, what went in, what comes out.
Inputs are the measured numbers of block 0 and five choices (four in block 1, and the heat of the burst, 1e11 GeV, in block 2). Second half: every measured number that the chain can be held against, with the distance in sigma.
Needs push_fit.py and its data only for the row on distances (its results are quoted here)."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad,solve_ivp
G,c,hb,kB=6.6743e-11,2.99792458e8,1.054571817e-34,1.380649e-23;eV=1.602176634e-19;yr=3.15576e7;Ms=1.98847e30;ly=9.4607e15;Mpc=3.0856776e22
MPl=np.sqrt(hb*c/G);MP=MPl/np.sqrt(8*np.pi);GeV=eV*1e9;MPg=MP*c*c/GeV;rP=c**5/(hb*G*G)                    # MPg: reduced Planck mass in GeV
def P(*a): print(*a)
P("0. measured inputs");As,ns_o,ns_s,r_o=2.10e-9,.9682,.0032,.034;T0,wb,wc,h,Nn=2.7255,.02237,.1200,.6736,3.044
Om=(wb+wc+.00064)/h**2;H0=h*1e5/Mpc;rc0=3*H0**2/(8*np.pi*G);wg=np.pi**2/15*(kB*T0)**4/(hb*c)**3/c**2/(rc0/h**2);wr=wg*(1+.2271*Nn)
P(f"   A_s={As:.2e}, T0={T0} K, omega_b={wb}, omega_c={wc}, H0={100*h:.2f}, Omega_m={Om:.4f}, N_eff={Nn}; omega_r={wr:.3e}")
P("1. choices, not measured: a ceiling 0.41 rho_Planck; the plateau field V0 tanh^2(phi/sqrt6 M_P) with a conserved charge; the push field A, m=0.8 H0; the floor of U0 = 0");rc=.41*rP
s6=np.sqrt(6);pe=s6/2*np.arcsinh(2/np.sqrt(3));pN=lambda N:s6/2*np.arccosh(np.cosh(2*pe/s6)+4*N/3)                                                       # field N e-folds before the end
V=lambda p:np.tanh(p/s6)**2;eps=lambda p:.5*(2/s6*2/np.sinh(2*p/s6))**2;
def d2(f,x,e=1e-4): return (f(x+e)-2*f(x)+f(x-e))/e**2
eta=lambda p:d2(V,p)/V(p)
def tilt(N): p=pN(N);return 1-6*eps(p)+2*eta(p),16*eps(p)
def plateau(N): p=pN(N);V0=As*24*np.pi**2*eps(p)/V(p);return V0,np.sqrt(V0/3),np.sqrt(V0*V(p)/3)                                                  # V0, m, H in M_P units
def Nstar(Trh):                                                                                                                                   # GeV or None = at once
    def f(N):
        V0,m,H=plateau(N);rend=V0*V(pe)*1.5*MPg**4;g=106.75 if (Trh is None or Trh>200) else 10.75
        rrh=rend if Trh is None else np.pi**2/30*g*Trh**4;T=(rrh*30/np.pi**2/g)**.25
        k=.05/Mpc*hb*c/GeV;return N-(np.log(H*MPg/k)+np.log(rrh/rend)/3+np.log((3.91/g)**(1/3)*kB*T0/GeV/T))
    N=brentq(f,20,80);V0,m,H=plateau(N);g=106.75 if (Trh is None or Trh>200) else 10.75;rend=V0*V(pe)*1.5*MPg**4
    return N,V0,m,H,(rend*30/np.pi**2/g)**.25 if Trh is None else Trh,rend
P("2. ripples of the first light -> plateau field.  A_s = V/(24 pi^2 eps), n_s = 1-6eps+2eta, r = 16eps (Mukhanov & Chibisov 1981; Starobinsky 1979)")
P("   e-folds between our ripples and the burst follow from the heat of the burst (Liddle & Leach 2003): N = ln(H_k a_0/k) + ln(rho_b/rho_end)/3 + ln((g_0/g_b)^(1/3) T_0/T_b)")
for T in (None,1e12,1e9,1e5,5e-3):
    N,V0,m,H,Tb,re=Nstar(T);n,r=tilt(N);P(f"   burst at {Tb:8.2e} GeV: N={N:.1f}  n_s={n:.4f} ({(n-ns_o)/ns_s:+.1f} sigma)  r={r:.4f}  m={m:.2e} M_P = {m*MPg:.2e} GeV")
N,V0,m,H,Tb,re=Nstar(None);n,r=tilt(N);mk=m*MP;Tmax=Tb;Tlo=10**brentq(lambda x:tilt(Nstar(10**x)[0])[0]-(ns_o-2*ns_s),0,15);Thi=Tmax*np.exp(-.75*(14-np.log(11)))
P(f"   n_s within 2 sigma asks for a burst above {Tlo:.1e} GeV; rare lumps that fall together by their own weight (link 7) ask for one below {Thi:.1e} GeV")
for T in (Tlo,Thi): q=Nstar(T);P(f"      at {T:.1e} GeV: N={q[0]:.1f}, n_s={tilt(q[0])[0]:.4f}, r={tilt(q[0])[1]:.4f}")
N,V0,m,H,Tb,re=Nstar(1e11);n,r=tilt(N);mk=m*MP;run=(tilt(N-.5)[0]-tilt(N+.5)[0])*1.
P(f"   carried on: T_b = 1e11 GeV, N={N:.1f}, n_s={n:.4f}, r={r:.4f}, running {-abs(run):.5f}, V0^(1/4)={V0**.25*MPg:.2e} GeV, H={H*MPg:.2e} GeV, m={m*MPg:.2e} GeV = {m:.2e} M_P")
rpl=V0*(8*np.pi)**-2*rP;P(f"   density of the plateau {rpl:.2e} kg/m3; the ceiling {rc:.2e} must lie above it: {rc/rpl:.1e} times. A ceiling of 5e57 (torsion) would be too low")
P("3. plateau field -> greatest mass of a cold ball.  M_c = 0.579 M_Pl^2/m (cold_ball_and_flip.py; 0.633 for a free field, Kaup 1968)")
Mc=.579*MPl**2/mk;Rc=8.5*hb/(mk*c);Mh=4*np.pi*MP/H;P(f"   M_c = {Mc*1e3:.2f} g, radius {Rc:.1e} m, {Mc/mk:.1e} quanta. Least patch that can run on the plateau, 4 pi M_P^2/H = {Mh*1e3:.2f} g: ratio {Mc/Mh:.2f}")
den=lambda M:3*c**6/(32*np.pi*G**3*M**2)
P(f"   the critical point, read as a density: a hole of {Mh*1e3:.1f} g has the mean density of the plateau, 3c^6/(32 pi G^3 M^2) = {den(Mh):.2e} kg/m3. One of a Sun: {den(Ms):.1e}, of 1e11 Suns: {den(1e11*Ms):.1e}")
P(f"   a ball growing meets the limit at {Mc*1e3:.1f} g; a hole dying passes the same place at {Mh*1e3:.1f} g, {5120*np.pi*G**2*Mh**3/(hb*c**4):.1e} s before its end, at {hb*c**3/(8*np.pi*G*Mh*kB):.1e} K")
P("4. cold balls -> a pile past the limit.  sigma = 2 pi (85 pi/(6 sqrt2))^(2/7) 2^(10/7) G^2 M^2/(c^(10/7) v^(18/7)) (Quinlan & Shapiro 1989; Mouri & Taniguchi 2002)")
Mb=.6*Mc;rho=.4*GeV/c**2*1e6;v=3e5;sg=2*np.pi*(85*np.pi/(6*np.sqrt(2)))**(2/7)*2**(10/7)*G**2*Mb**2/(c**(10/7)*v**(18/7));rate=rho/Mb*sg*v;nb=1e12*Ms/Mb
P(f"   ball of 0.6 M_c = {Mb*1e3:.1f} g, dark-matter density near the Sun 0.4 GeV/cm3, 300 km/s: cross-section {sg:.1e} m2; one ball waits {1/rate/yr:.1e} years for a partner")
ev=.5*nb*rate*yr;tsw=1e24;P(f"   if all dark matter of a galaxy (1e12 Suns) were such balls: {ev:.1e} meetings a year, {ev*1.4e10:.1f} so far, {ev*tsw:.1e} before its strays fall into holes (~1e24 years)")
P(f"   one birth per galaxy needs only {1/np.sqrt(ev*tsw):.1e} of the dark matter to be balls")
lam=2*np.pi*hb/(mk*v);P(f"   loose quanta instead of balls: {rho/mk*lam**3:.0e} per state at 300 km/s. They cannot settle into one state late; balls must be left over from the burst")
nc=.12*m**2*MP*c*c/(hb/(MP*c))**3/(mk*c*c);sv=2*np.pi*G**2*mk**2/c**3;P(f"   without a kept charge the quanta of a ball meet and vanish into ripples of gravity (sigma v = 2 pi G^2 m^2/c^3) in {1/(nc*sv):.0e} s")
P("5. pile -> hole, as U0 sees it.  R = 2GM/c^2; t = 5120 pi G^2 M^3/(hbar c^4) (Schwarzschild 1916; Hawking 1974)")
Mp=1.2*Mc;t=5120*np.pi*G**2*Mp**3/(hb*c**4);P(f"   pile of 1.2 M_c = {Mp*1e3:.1f} g: R = {2*G*Mp/c**2:.1e} m, gone after {t:.1e} s in a flash of {Mp*c*c:.1e} J = {Mp*c*c/4.184e12:.0f} kilotons of TNT. In {Mp*1e3:.1f} g, out {Mp*1e3:.1f} g")
P("6. inside -> the ceiling, the flip, the plateau.  H^2 = (8 pi G/3) rho (1-rho/rho_c) (Ashtekar, Pawlowski & Singh 2006). Runs in cold_ball_and_flip.py: every one lands on the plateau")
P(f"   turn lasts 1/sqrt(24 pi G rho_c) = {1/np.sqrt(24*np.pi*G*rc):.1e} s")
def books(T,g): x=(3.91/g)**(1/3)*T0*kB/(T*GeV);return np.pi**2/30*g*(T*GeV)**4/(hb*c)**3/c**2*x**3/(Om*rc0)
P("7. plateau -> burst, books inside against books outside")
gs=106.75;arh=(3.91/gs)**(1/3)*T0*kB/(Tb*GeV);R0=46.5e9*ly;Vb=4/3*np.pi*(R0*arh)**3;rrh=np.pi**2/30*gs*(Tb*GeV)**4/(hb*c)**3/c**2
Mm=4/3*np.pi*R0**3*Om*rc0;P(f"   all that we see (radius 46.5 billion light-years) was {R0*arh:.1e} m wide in radius at the burst and held {rrh*Vb:.1e} kg of light; its matter today: {Mm:.1e} kg = {Mm/Ms:.1e} Suns. Thinning took {rrh*Vb/Mm:.1e} times what is left")
P(f"   so 'our food = the matter that we see' (V3.34) fails by that factor for any start by heat; even a burst at 5 MeV leaves {books(5e-3,10.75):.1e}")
P(f"   from outside: inside energy + energy of gravity = M c^2 at all times. For the part that we see today: {Mm*c*c:.1e} J of matter against {Mp*c*c:.1e} J seen by U0 (Blau, Guendelman & Guth 1987; Arnowitt, Deser & Misner 1962)")
from scipy.special import erfcinv
sh=1/np.sqrt(ev*tsw)
fb=sh*wc/(wb+wc)/books(1e11,106.75);nu=np.sqrt(2)*erfcinv(fb)
P(f"   balls: {sh:.0e} of the dark matter means {fb:.0e} of all energy at the burst, a {nu:.0f}-sigma rarity (Press & Schechter 1974). Ordinary lumps of the field close after ~14 e-folds (Eggemeier, Niemeyer & Easther 2021), such rare ones ln({nu:.0f}) = {np.log(nu):.1f} earlier: {14-np.log(nu):.1f}. Before a burst of 1e11 GeV there are {4/3*np.log(Tmax/1e11):.1f}")
P("8. burst -> light elements, first light")
e10=273.9*wb;Yp=.24696*(e10/6.129)**.039*(Nn/3.044)**.163;DH=2.51*(e10/6.129)**-1.597
zeq=Om*h*h/wr-1;P(f"   eta = {e10:.3f}e-10; helium {Yp:.4f}, deuterium {DH:.2f}e-5 (fits of Fields, Olive, Yeh & Young 2020); matter overtakes light at z = {zeq:.0f}")
P("9. zone -> push -> its end.  A''+3HA'+m^2 A=0, 3H^2 = rho_m+rho_r+rho_A")
def push(mm,Om_,h_,plot=False):
    OR=wr/h_**2;f=lambda x,y:(lambda E:[y[1]/E,-3*y[1]-mm*mm*y[0]/E])(np.sqrt(Om_*np.exp(-3*x)+OR*np.exp(-4*x)+(y[1]**2+mm*mm*y[0]**2)/6))
    def end(A): s=solve_ivp(f,(-6,0),[A,0],rtol=1e-9,atol=1e-11);return (s.y[1,-1]**2+mm*mm*s.y[0,-1]**2)/6-(1-Om_-OR)
    A=brentq(end,np.sqrt(6*(1-Om_-OR))/mm*.99,np.sqrt(6*(1-Om_-OR))/mm*2.5);s=solve_ivp(f,(-6,5.5),[A,0],rtol=1e-9,atol=1e-11,dense_output=True,max_step=.01)
    x=np.linspace(-6,5.5,40001);y=s.sol(x);E2=Om_*np.exp(-3*x)+OR*np.exp(-4*x)+(y[1]**2+mm*mm*y[0]**2)/6;w=(y[1]**2-mm*mm*y[0]**2)/(y[1]**2+mm*mm*y[0]**2);rA=(y[1]**2+mm*mm*y[0]**2)/6
    q=.5*(Om_*np.exp(-3*x)+2*OR*np.exp(-4*x)+rA*(1+3*w))/E2;tH=9.7779e9/h_;tt=np.concatenate([[0],np.cumsum((1/np.sqrt(E2[1:])+1/np.sqrt(E2[:-1]))/2*np.diff(x))])*tH;i0=np.argmin(abs(x));t0=tt[i0]+tH*2/3/np.sqrt(E2[0])*0
    ia=i0+np.argmax(q[i0:]>0);iz=i0+np.argmax(y[0,i0:]<0);return A,A-y[0,i0],w[i0],q[i0],tt[i0]+tH/np.sqrt(E2[0])*.6,(tt[ia]-tt[i0]),(tt[iz]-tt[i0]),rA[-4000:].mean()/(Om_*np.exp(-3*x[-4000:])).mean() if 0 else np.mean(rA[-4000:]*np.exp(3*x[-4000:]))/Om_
for mm,O,hh in ((.5,.306,.677),(.64,.3089,.6739),(.8,.3125,.669),(.87,.3153,.6664),(1.,.319,.660)):
    a=push(mm,O,hh);P(f"   m={mm:.2f} H0: A_i={a[0]:.2f} M_P, w0={a[2]:.3f}, q0={a[3]:.2f}, age {a[4]/1e9:.2f} billion years, speeding up ends in {a[5]/1e9:.0f}, field first at the floor in {a[6]/1e9:.0f} billion years, A:matter = {a[7]:.0f}:1 at the end; has rolled {a[1]:.2f} M_P: a touch on light of {2*np.radians(.277)/a[1]:.3f}/M_P turns it by 0.277 degrees")
    if mm==.8: age=a[4]
P("10. end -> U0.  H = 2/(3t), T = hbar c^3/(8 pi G M k)")
ML=1e11*Ms;tL=5120*np.pi*G**2*ML**3/(hb*c**4)/yr;P(f"   last great hole 1e11 Suns: {tL:.1e} years at {hb*c**3/(8*np.pi*G*ML*kB):.1e} K. By then H = {2/(3*tL):.0e} per year, {2/(3*tL*yr)/H0:.0e} of today's: endless, still, floor zero, holding remains. These are the marks of U0")
P("11. closing.  births per dead zone = balls x chance of a meeting x chance to catch >= 1 (Watson & Galton 1875)")
ng=4/3*np.pi*R0**3*Om*rc0*wc/(wb+wc)/(1e12*Ms);P(f"   dark matter in the part that we see = {ng:.1e} galaxies of 1e12 Suns. Births >= 1 needs a share of balls above {1/np.sqrt(ev*tsw*ng):.0e}, and a chance to catch above {1/(ev*tsw*ng):.0e} if all of it were balls")
P("12. disorder along the round, in k.  S = 4 pi G M^2/(hbar c); s = 2891 per cm3 today (Bekenstein 1973; Planck 2018)")
S1=4*np.pi*G*Mp**2/(hb*c);S2=2891.2e6*4/3*np.pi*R0**3;S3=1.05e77*1e22*Mm*wc/(wb+wc)/ML;P(f"   ball in one state ~0 -> hole of the pile {S1:.1e} -> our start (part that we see) {S2:.1e} -> its matter in holes of 1e11 Suns {Mm/ML*4*np.pi*G*ML**2/(hb*c):.1e} -> their light 4/3 of that. It only grows")
P("\nHELD AGAINST MEASUREMENT (chain | measured | distance)")
row=lambda nm,a,b,s,note='':P(f"   {nm}: {a:.5g} | {b:.5g} +- {s:.2g} | {abs(a-b)/s:.1f} sigma {note}")
row("tilt of the first light",n,.9649,.0042,"(Planck 2018 alone)");row("  Planck+ACT+SPT+BICEP",n,ns_o,ns_s,"(arXiv:2512.10613)");row("  Planck+ACT with DESI's distances",n,.9743,.0034,"(P-ACT-LB)");row("running of the tilt",-abs(run),.0062,.0052,"(ACT DR6)")
row("lithium x1e10, any hot start",4.7,1.6,np.hypot(.3,.7),"(not LMU's own)");P("   sum of neutrino masses: at least 0.059 eV from oscillations | below 0.052 (95%) from first light and galaxies | the two measurements disagree")
P(f"   ripples of gravity r: {r:.4f} | < 0.034 (95%) | passes, {.034/r:.0f} times below");row("deviation from pure noise f_NL",5/12*(1-n),-.1,5.0,"(Planck PR4)")
row("helium",Yp,.2458,.0013,"(LBT 2026)");row("deuterium x1e5",DH,2.547,np.hypot(.029,.11),"(PDG; error with the nuclear rates)");row("light species",Nn,2.990,.070,"(first light + galaxies + elements 2026)")
row("curvature Omega_k",0.,.0023,.0011,"(DESI DR2 + first light)");row("age against the oldest star, billion years",age/1e9,12.,.5,"(HD 140283, must not be older: passes)")
row("local expansion rate at m=0.8",66.9,73.50,np.hypot(.81,.35),"(A&A 708, A166)");row("  the same without any push field, constant",68.17,73.50,np.hypot(.81,.28))
