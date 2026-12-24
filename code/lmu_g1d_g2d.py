#!/usr/bin/env python3
"""
LMU G1-d + G2-d execution (2026-06-11).

G2-d: run the Gover-Kopinski-Waldron 2023 (arXiv:2310.19269) admissibility
criterion over the LMU child-bang stress list.
  GKW conventions: g = tau^{2 alpha} g_phys, alpha<0; alpha_FLRW = -2/(3w+1);
  trace asymptotics eq (14): (1/4)T - Lambda =
      -(3/2) alpha(alpha+1) t^{2(alpha-1)} + 2(alpha-1) H_ext t^alpha
      - (t^2/12)(alpha-1)(alpha-2) R_{g_gamma} + O(t^4).
  R6: the leading coefficient is RECOMPUTED below from raw Friedmann,
  not inherited.

G1-d: Luebbe-Tod 2009 (J. Math. Phys. 50, 112501; arXiv:0710.5552)
  Thm 3.3 hypotheses are boundedness-type:
   (i)  ||R||_tractor bounded along gamma  -> coordinates;
   (ii) ||R^(1,k+1)||, ||R^(k+1)|| bounded -> C^k conformal-metric extension
        (engine: Whitney Thm 3.2, needs C^{k+1} on A with BOUNDED (k+1)-th
        derivatives -- boundedness, never continuity, of the top order).
  Below: the derivative ladder of the LMU crossing channels is recomputed
  and placed on that hypothesis ladder.
"""
import sympy as sp

ok = lambda b: "PASS" if b else "FAIL"
print("="*72)
print("PART A -- G2-d: GKW criterion, recomputed and applied")
print("="*72)

# ---- A1. alpha(w) map -------------------------------------------------
w, alpha, eta, A, rho_r0, rho_d0, q = sp.symbols(
    'w alpha eta A rho_r0 rho_d0 q', positive=False)
alpha_of_w = -2/(3*w+1)
table = [("radiation", sp.Rational(1,3)), ("dust", 0), ("stiff", 1),
         ("dust-image w'=-2/3", sp.Rational(-2,3)), ("Lambda-like", -1)]
print("\nA1. alpha = -2/(3w+1)  [GKW Sec III]")
for name, wv in table:
    av = sp.nsimplify(alpha_of_w.subs(w, wv)) if wv != -1 else sp.oo
    driver = (wv != -1) and (sp.simplify(alpha_of_w.subs(w, wv)) < 0)
    print(f"   {name:22s} w={str(wv):5s} alpha={str(av):5s} "
          f"can-drive-isotropic-singularity: {driver}")

# ---- A2. R6 recompute of GKW (14) leading trace coefficient -----------
# Pure-w FLRW, 8 pi G = 1, conformal time eta = canonical time t.
# a(eta) = A eta^{-alpha} with alpha = -2/(3w+1)  (so a ~ eta^{2/(3w+1)}).
print("\nA2. leading trace coefficient from raw Friedmann (R6)")
a = A*eta**(-alpha)
H_proper = sp.diff(a, eta)/a**2          # H = a'/a^2 (conformal time)
rho = 3*H_proper**2                      # Friedmann, flat, 8piG=1
w_of_alpha = -(2+alpha)/(3*alpha)        # invert alpha(w)
trace = -(1-3*w_of_alpha)*rho            # T^a_a = -(rho-3p) = -(1-3w) rho
lhs = sp.simplify(sp.Rational(1,4)*trace)
target = -sp.Rational(3,2)*alpha*(alpha+1)*A**(-2)*eta**(2*(alpha-1))
print("   (1/4)T^a_a =", sp.simplify(lhs))
print("   GKW (14) leading term (|grad tau|^2 = A^-2 here):", target)
print("   match:", ok(sp.simplify(lhs-target) == 0))
print("   -> at alpha=-1 (radiation) the coefficient alpha(alpha+1)=0:")
print("      the t^{2(alpha-1)} = t^{-4} trace slot is CLOSED; the worst")
print("      allowed trace divergence at a radiation bang is t^{-1} (H_ext).")

# ---- A3. passenger trace powers at the radiation bang (alpha=-1) ------
print("\nA3. passenger trace contributions on a(eta)=A*eta  (alpha=-1)")
a_rad = A*eta
slots = {-1: "H_ext slot, eq (14)", 0: "Lambda/t^0 slot (absorbed in Lambda)",
         2: "R_{g_gamma} t^2 slot", 3: "inside O(t^2..4) tail"}
passengers = [("dust-image  w'=-2/3", sp.Rational(-2,3), None),
              ("frozen A (potential) w=-1", -1, None),
              ("stiff/kinetic branch w=+1", 1, None),
              ("A-oscillation residue", None, eta**3*sp.cos(q*sp.log(eta)))]
for name, wp, prof in passengers:
    if prof is None:
        p = int(-3*(1+wp))                # trace ~ a^{-3(1+w)} ~ eta^p
        allowed = p in slots or p >= 2
        slot = slots.get(p, "NO SLOT -- forbidden") if not (p>=2) else slots[2]
        print(f"   {name:28s} trace ~ eta^{p:+d}  -> "
              f"{slot if allowed else 'NO SLOT between closed t^-4 and t^-1'}"
              f"  [{'ADMISSIBLE' if allowed else 'FORBIDDEN'}]")
    else:
        print(f"   {name:28s} trace ~ eta^3 * cos(q ln eta) -> {slots[3]}"
              f"  [ADMISSIBLE]")
print("   NOTE: stiff trace ~ eta^-6 is WORSE than the closed t^-4 slot ->")
print("   GKW independently reproduces condition G2-c (kill the t^{-1/2}")
print("   scalar branch) from causal-structure admissibility alone.")

# ---- A4. dust-image <-> H_ext coefficient dictionary ------------------
print("\nA4. dust-image 1/t coefficient -> implied H_ext")
rho_d = rho_d0/a_rad                      # w'=-2/3: rho ~ a^{-1}
tr_d  = -(1-3*sp.Rational(-2,3))*rho_d    # = -3 rho_d
c_over_t = sp.simplify(sp.Rational(1,4)*tr_d*eta)   # coeff of 1/eta
H_ext = sp.solve(sp.Eq(c_over_t, 2*(-1-1)*sp.Symbol('Hext')),
                 sp.Symbol('Hext'))[0]
print("   (1/4)T|_{1/t} =", c_over_t, "/t ;  GKW slot = -4 H_ext / t")
print("   => implied H_ext =", sp.simplify(H_ext), " (finite, well-defined)")
print("   [implied-by-matching; H_ext = -I_sigma.I_gamma not independently")
print("    recomputed -- tractor implementation out of scope]")

# ---- A5. Friedmann series: dust-image enters a(eta) at relative eta^3 -
print("\nA5. scale-factor series with the image component (consistency)")
c3 = sp.symbols('c3')
a_ser = A*eta*(1 + c3*eta**3)
fried = sp.expand(sp.diff(a_ser, eta)**2
                  - sp.Rational(1,3)*(rho_r0 + rho_d0*a_ser**3))
sol0 = sp.solve(sp.Eq(fried.coeff(eta, 0), 0), rho_r0)[0]
sol3 = sp.solve(sp.Eq(fried.subs(rho_r0, sol0).coeff(eta, 3), 0), c3)[0]
print(f"   rho_r0 = {sol0},  c3 = {sp.simplify(sol3)}")
print("   -> correction enters a(eta) at RELATIVE eta^3 (Block-1 reproduced)")
print("      while its TRACE diverges as 1/t: same coefficient, two faces.")

print()
print("="*72)
print("PART B -- G1-d: LT09 hypothesis ladder vs the crossing channels")
print("="*72)

# ---- B1. spine channel: A-residue derivative ladder -------------------
print("\nB1. spine (conformal-factor) channel f = eta^3 cos(q ln eta)")
f = eta**3*sp.cos(q*sp.log(eta))
d = [sp.simplify(sp.diff(f, eta, n)) for n in range(5)]
lead = lambda e: sp.simplify(sp.expand(e).as_leading_term(eta))
for n in (2,3,4):
    print(f"   f^({n}) leading as eta->0+ :", lead(d[n]))
print("   f''  -> 0 (continuous);  f''' bounded, log-periodic, NO limit;")
print("   f'''' ~ 1/eta unbounded  =>  exactly C^{2,1}, not C^{3,alpha}.",
      ok(lead(d[2]).has(eta) and not lead(d[3]).has(1/eta)
         and sp.degree(sp.denom(sp.together(lead(d[4]))), eta) == 1))
print("   This kink sits in the CONFORMAL FACTOR a-hat; the conformal class")
print("   of the FRW spine is exactly flat => tractor curvature == 0")
print("   (Weyl=0, Cotton-York=0 in every conformal frame; conformal")
print("   invariance of tractor curvature, Bailey-Eastwood-Gover 1994)")
print("   => LT09 Thm 3.3 hypotheses hold at EVERY order k, trivially;")
print("   the extension it certifies is the smooth conformal structure.")
print("   => [G1-d] does NOT obstruct the spine: it constrains Omega-hat,")
print("      which LT09 deliberately does not see -> merges into [G1-Omega].")

# ---- B2. TT channels: where the LT09 ladder actually bites ------------
print("\nB2. TT sector, class horn (parent frozen U child AT-regular)")
k, h0 = sp.symbols('k h0', positive=True)
hp = h0*(sp.cos(k*eta) + k*eta*sp.sin(k*eta))     # parent, eta<0
hc = h0*3*(sp.sin(k*eta)/(k*eta) - sp.cos(k*eta))/(k*eta)**2  # ~ j0 reg.
hc = h0*sp.sin(k*eta)/(k*eta)                     # j0(k eta), child eta>0
jumps = [sp.limit(sp.diff(hc, eta, n), eta, 0, '+')
         - sp.limit(sp.diff(hp, eta, n), eta, 0, '-') for n in range(3)]
print("   [h], [h'], [h''] =", [sp.simplify(j) for j in jumps])
print("   match: [h]=[h']=0 (shell-free, [K]=0), [h''] = -(4/3)k^2 h0:",
      ok(jumps[0] == 0 and jumps[1] == 0
         and sp.simplify(jumps[2] + sp.Rational(4,3)*k**2*h0) == 0))
print("   => h'' jumps => h''' contains -(4/3)k^2 h0 * delta(eta)")
print("   => Weyl (2nd derivs) in L^inf with jump [E-channel, e^{-2N}],")
print("      Cotton (3rd derivs) DISTRIBUTIONAL =>")
print("      ||R||_tractor not bounded => class horn FAILS LT09 (i):")
print("      it is an impulsive-wave-type interface (C^{1,1} metric class),")
print("      physically standard (Lichnerowicz [K]=0 holds) but OUTSIDE")
print("      the LT09 conformal-gauge-singularity extension class.")
print("   Smooth horn: h analytic through Sigma => passes LT09 at all k;")
print("      price = forced child anisotropic stress pi_ij (Tod 2015 eq 17).")

print("\nVERDICTS")
print("  [G1-d] CLOSED as a check: LT09 hypotheses verbatim boundedness-")
print("         type (L^inf accepted at the order tested). Spine: LT09")
print("         trivial, knife-edge entirely in Omega-hat -> [G1-d] merges")
print("         into [G1-Omega]. TT: LT09 ladder formalizes the horn")
print("         dichotomy -- smooth horn passes at all orders, class horn")
print("         sits outside class (i) at amplitude e^{-2N}; this is the")
print("         precise rung of Tod 2007's 'conformal metric not smooth'.")
print("  [G2-d] EXECUTED: GKW trace asymptotics (leading coefficient")
print("         recomputed from Friedmann, exact match) close even the")
print("         t^{-4} slot at alpha=-1; the admissible trace hierarchy at")
print("         a radiation bang is exactly {t^{-1}(H_ext), t^0(Lambda),")
print("         t^2, ...}. LMU's contaminated bang fills exactly the")
print("         allowed slots: dust-image -> H_ext, frozen-A -> Lambda,")
print("         oscillation -> tail; the stiff branch has NO slot --")
print("         GKW independently reproduces G2-c. Magnetic contaminant:")
print("         trace-blind here; LNST 2408.10736 no-go stands.")
