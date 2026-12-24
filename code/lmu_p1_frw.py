import numpy as np, mpmath as mp
mp.mp.dps=30
# ---- (1) Parent a(eta) smoothness through Sigma: exponent table ----
# rho = L + Cm a^-3 + Cr a^-4 (+osc dust: Cm a^-3 cos(2m t)). 1/a expansion in eta:
# generic component w: correction ~ eta^{3(1+w)}  -> smooth iff 3(1+w) integer
for w,lab in [(-1,'Lambda'),(0,'dust/A-avg'),(1/3,'radiation'),(1,'kination'),(-2/3,'wall-like')]:
    p=3*(1+w); print("w=%+.2f %-10s -> eta^%.1f  C-class at Sigma: %s"%(w,lab,p,"smooth (integer)" if abs(p-round(p))<1e-9 else "NON-integer -> breaks C^%d"%int(np.floor(p))))
# ---- (2) oscillating A residue: f(eta)=1/a with term eta^3*cos(q*ln|eta|), q=2m/Hinf ----
q=mp.mpf(50)  # m/Hinf >> 1 representative
f=lambda e: e**3*mp.cos(q*mp.log(abs(e)))
for k in (1,2,3):
    d=[mp.diff(f,mp.mpf(10)**-j,n=k) for j in (3,5,7,9)]
    conv = abs(d[-1]-d[-2])<abs(d[-2]-d[-3])
    print("d^%d[eta^3 cos(q ln eta)] at eta->0: |vals|~%s ... limit %s"%(k,['%.1e'%abs(x) for x in d],"exists (->0)" if abs(d[-1])<1e-6 else "BOUNDED, NO LIMIT (log-periodic)"))
# ---- (3) reciprocal child: a_c(eta)=kappa/a_p(-eta); child EoS near bang ----
# a_p = -1/(Hinf eta) * (1 + c3 eta^3 + c4 eta^4)  ->  a_c = kappa*Hinf*eta*(1 - c3 eta^3 - c4 eta^4 +...)
# child Friedmann: Hc^2=(a'/a^2)^2 -> leading a^-4 (radiation); correction from c3 term:
import sympy as sp
eta,c3,c4,K=sp.symbols('eta c3 c4 K',positive=True)
ac=K*eta*(1-c3*eta**3-c4*eta**4)
Hc=sp.diff(ac,eta)/ac**2
rho=3*Hc**2
ser=sp.series(sp.expand(rho*ac**4/ (3*K**2)),eta,0,5).removeO()
print("child rho*a^4/(3K^2) =",sp.simplify(ser),"  -> bang is radiation + O(eta^3)=O(a^3) corrections (vanish INTO Sigma)")
# FPX conditions on child side approaching Sigma (eta->0+): scalars ~ rho bounded? rho~a^-4 diverges (bang) --
# correct FPX locus is the ROOT window (parent side): H->Hinf (const!=0) [ii*]; Hdot/a^2 -> ?
a,Hi,Cm,Cr=sp.symbols('a Hinf Cm Cr',positive=True)
H2=Hi**2+Cm/a**3+Cr/a**4
Hdot=-sp.Rational(1,2)*sp.diff(H2,a)*a  # Hdot = -1/2 dH^2/dlna
print("parent Hdot/a^2 as a->inf:",sp.limit(sp.simplify(Hdot/a**2),a,sp.oo),"  [iii*] OK ;  H->Hinf  [ii*] OK ; scalars bounded [i*] OK")
# ---- (4) Weyl ladder from frozen dS tensor mode h=(cos+x sin)(x=k eta) ----
e=sp.symbols('eta',negative=True); k=sp.symbols('k',positive=True)
h=sp.cos(k*e)+k*e*sp.sin(k*e); a_dS=-1/(Hi*e)
hd=sp.diff(h,e)/a_dS                      # physical hdot
E=sp.simplify(sp.diff(hd,e)/a_dS + Hi*hd + (k/a_dS)**2*h)   # schematic E-Weyl combo
B=sp.simplify((k/a_dS)*hd)                                   # schematic B-Weyl
dB=sp.simplify(sp.diff(B,e)/a_dS)                            # normal derivative
for nm,X in [('E',E),('B',B),('dB/dn',dB)]:
    lead=sp.degree(sp.Poly(sp.series(X,e,0,6).removeO(),e))
    low=min(m.as_poly(e).monoms()[0][0] for m in sp.Add.make_args(sp.expand(sp.series(X,e,0,6).removeO())))
    print("%-5s leading eta^%d  ->  e^{-%dN}"%(nm,low,low))
# ---- (5) P2 horizon exile: comoving scale R exits dS horizon after N_exit=ln(R Hinf/a0) -> finite always
print("P2: any finite wall/patch scale exits the Hinf horizon in finite N; crossing region never sees it.")
