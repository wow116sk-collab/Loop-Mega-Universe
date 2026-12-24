"""
LMU V3.4 - Matter-ladder forward map (teaching demo)
=====================================================
Implements the equations of motion of Part I (Module L-3) and runs them
as a forward map  ENVIRONMENT -> FATE  for three well-measured galaxies:

    Sgr A*     (field host)        -> L3      (lands ON M-sigma)
    M87        (cluster BCG)       -> L2      (above M-sigma, spun DOWN by mergers)
    NGC 1277   (isolated relic)    -> L3-relic(over-massive by super-Edd, spin frozen HIGH)

The physics is STANDARD galaxy-evolution (Bondi/Salpeter/King/Chandrasekhar/
Thorne/Hughes-Blandford/Gonzalez-Campanelli). The *assembly* of these standard
pieces into an eating-position ladder is Pitarn's [Design].
Absolute masses are CALIBRATION, not predictions (Part I, sec 8 says so);
the genuine non-circular output is the spin decoupling (relic high vs cluster low).

Tags: [Fact] measured/peer-reviewed  [Hypothesis] literature support
      [Design] structural choice      [Auditor] editor note
"""
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------
# 1. PHYSICS-FIXED coefficients (NOT free) -- Part I, sec 3 left column
# ----------------------------------------------------------------------
TAU_SAL = 0.045   # Salpeter e-fold [Gyr]               Salpeter (1964)        [Fact]
A_EQ    = 0.998   # max prograde spin                   Thorne (1974)          [Fact]
C_MRG   = 0.5     # spin-down norm (from a ~ N^-1/2)     Hughes & Blandford 03  [Fact]
XI      = 2.0     # v_esc = xi * sigma                                         [Fact]
A_KICK  = 1.2e4   # mass-asymmetry recoil scale [km/s]   Gonzalez (2007)        [Fact]
H_KICK  = 6.9e3   # spin recoil scale [km/s]             Campanelli (2007)      [Fact]

# ----------------------------------------------------------------------
# 2. CALIBRATED-free coefficients (the 5 knobs) -- Part I, sec 3 middle
#    Tuned ONCE for all galaxies, never per object.
# ----------------------------------------------------------------------
C_ACC   = 1.5     # spin-up rate
K_MRG   = 0.08    # merger normalisation (per Gyr, sigma folded in) -- dyn-friction paced
BETA    = 2.0     # feedback sharpness
MG_HALF = 1.0e7   # gas half-supply mass [Msun]
Q_TYP   = 0.25    # typical merger mass ratio

# ----------------------------------------------------------------------
# 3. M-sigma ceiling -- McConnell & Ma (2013)  [Fact]
#    log10(M/Msun) = 8.32 + 5.64 * log10(sigma/200)
# ----------------------------------------------------------------------
def M_sigma(sigma):
    return 10.0 ** (8.32 + 5.64 * np.log10(sigma / 200.0))

# ----------------------------------------------------------------------
# 4. Equations of motion -- Part I, Eqs (2)-(7)
#    state y = [M_bh, a_spin, M_gas, n_gal, N_merg]
# ----------------------------------------------------------------------
def rhs(t, y, env):
    M_bh, a_sp, M_gas, n_gal, N = y
    M_bh  = max(M_bh, 1.0)
    M_gas = max(M_gas, 0.0)
    n_gal = max(n_gal, 0.0)

    sigma    = env["sigma"]
    f_edd    = env["fEdd"](t)        # Eddington ratio (may exceed 1 = super-Edd)
    Mdotcool = env["Mcool"](t)       # cold-gas inflow [Msun/Gyr]

    # --- feedback cap C(M,sigma): Eq (4) ---
    if f_edd > 1.0:
        C = 1.0                                              # super-Edd, photon-trapped
    else:                                                    #   [Hyp] Inayoshi+2016
        C = max(0.0, 1.0 - (M_bh / M_sigma(sigma)) ** BETA)  # King (2003) regulation

    # --- accretion growth: Eq (3) ---
    throttle = M_gas / (M_gas + MG_HALF)                     # supply throttle (Bondi vs Edd)
    Mdot_acc = f_edd * throttle * C * M_bh / TAU_SAL

    # --- merger growth (eating): Eq (5) ---
    Gamma_mrg = K_MRG * n_gal * (sigma / 200.0)              # dyn-friction-paced eating
    Mdot_mrg  = Gamma_mrg * Q_TYP * M_bh

    # --- spin: Eq (6) ---
    da = ( C_ACC * (Mdot_acc / M_bh) * (A_EQ - a_sp)         # coherent accretion spins up
           - C_MRG * Gamma_mrg / (1.0 + N) * a_sp )          # random mergers spin down

    # --- gas / companions / merger count: Eq (7) ---
    dM_gas = Mdotcool - Mdot_acc
    dn_gal = -Gamma_mrg
    dN     = +Gamma_mrg
    return [Mdot_acc + Mdot_mrg, da, dM_gas, dn_gal, dN]

# ----------------------------------------------------------------------
# 5. Off-ramp: ejection FRACTION (recoil > escape) -- Eq (8)
#    feject = P(v_recoil > v_esc) over random merger geometry (q, theta),
#    matching the doc's per-merger Monte-Carlo (NOT a single deterministic kick).
# ----------------------------------------------------------------------
def f_eject(a_sp, sigma, n=20000, rng=np.random.default_rng(0)):
    q = rng.uniform(0.1, 1.0, n)                 # merger mass ratio
    cth = rng.uniform(-1.0, 1.0, n)              # isotropic spin-orbit angle
    eta = q / (1.0 + q) ** 2
    v_m = A_KICK * eta ** 2 * (1.0 - q) / (1.0 + q)
    v_s = H_KICK * eta ** 2 * a_sp * cth          # in-plane spin recoil (simplified)
    v_recoil = np.hypot(v_m, v_s)
    v_esc = XI * sigma
    return float(np.mean(v_recoil > v_esc)), v_esc

# ----------------------------------------------------------------------
# 6. Three real, data-rich galaxies (measured anchors + sources)
#    smooth turn-offs so the stiff solver behaves.
# ----------------------------------------------------------------------
def step_off(t, t0, w=0.05):           # smooth 1->0 around t0
    return 1.0 / (1.0 + np.exp((t - t0) / w))

galaxies = {
 "Sgr A*  (field -> L3)": dict(
     sigma=105,                                       # MW bulge sigma [km/s]   [Fact ~]
     fEdd=lambda t: 0.30 * np.exp(-t / 4.0),          # sub-Edd, declining
     Mcool=lambda t: 1.0e7 * np.exp(-t / 5.0),        # modest gas trickle
     Mgas0=3.0e7, ngal0=0.6,                          # a few companions
     M_obs=4.30e6, src="GRAVITY 2022 / Genzel & Ghez (Nobel 2020)"),

 "M87     (cluster -> L2)": dict(
     sigma=324,                                       # [Fact]
     fEdd=lambda t: 0.80 * np.exp(-t / 6.0),
     Mcool=lambda t: 4.0e9 * np.exp(-t / 5.0),        # gas-rich BCG
     Mgas0=2.0e9, ngal0=6.0,                          # many companions -> several mergers
     M_obs=6.5e9, src="EHT Collab 2019 / Gebhardt 2011"),

 "NGC 1277 (isolated -> L3-relic)": dict(
     sigma=317,                                       # [Fact]
     fEdd=lambda t: 3.0 * step_off(t, 0.7),           # super-Edd cocoon, then OFF
     Mcool=lambda t: 7.0e9 * step_off(t, 0.7),        # red-nugget: fast then cut off
     Mgas0=8.0e8, ngal0=0.0,                          # NO companions -> NO mergers
     M_obs=4.9e9, src="Walsh+2016 / Krajnovic+2018  (use this, NOT vdBosch 1.7e10)"),
}

# ----------------------------------------------------------------------
# 7. Run the forward map
# ----------------------------------------------------------------------
T_END = 13.5  # Gyr
results = {}
for name, env in galaxies.items():
    y0 = [1.0e4, 0.0, env["Mgas0"], env["ngal0"], 0.0]      # 1e4 Msun seed
    sol = solve_ivp(rhs, [0, T_END], y0, args=(env,),
                    method="Radau", dense_output=True,
                    rtol=1e-7, atol=1e-3, max_step=0.02)
    Mf, af, Mgf, ngf, Nf = sol.y[:, -1]
    fej, vesc = f_eject(af, env["sigma"])
    offset = np.log10(Mf / M_sigma(env["sigma"]))
    results[name] = dict(M=Mf, a=af, N=Nf, offset=offset,
                         fej=fej, vesc=vesc, sol=sol, env=env)

# ----------------------------------------------------------------------
# 8. Report
# ----------------------------------------------------------------------
print(f"{'galaxy':32s} {'M_model':>10s} {'M_obs':>10s} {'a*':>5s}"
      f" {'N_mrg':>6s} {'dex M-sig':>10s} {'v_esc':>6s} {'f_eject':>8s}")
print("-" * 98)
for name, r in results.items():
    env = r["env"]
    print(f"{name:32s} {r['M']:10.2e} {env['M_obs']:10.2e} {r['a']:5.2f}"
          f" {r['N']:6.1f} {r['offset']:+10.2f} {r['vesc']:6.0f} {r['fej']*100:7.0f}%")

a_relic   = results["NGC 1277 (isolated -> L3-relic)"]["a"]
a_cluster = results["M87     (cluster -> L2)"]["a"]
print(f"\n>>> Spin decoupling  Delta a* = a(relic) - a(cluster) = "
      f"{a_relic - a_cluster:+.2f}")
print(">>> (this is the non-circular structural output -- forced by topology, not tuned)")

# ----------------------------------------------------------------------
# 9. Plot: four fates from one mechanism
# ----------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))
colors = {"Sgr A*  (field -> L3)": "#2a7", "M87     (cluster -> L2)": "#c63",
          "NGC 1277 (isolated -> L3-relic)": "#36c"}
for name, r in results.items():
    sol = r["sol"]; c = colors[name]
    ax1.semilogy(sol.t, sol.y[0], color=c, lw=2, label=name.split("(")[0].strip())
    ax1.scatter([T_END], [r["env"]["M_obs"]], color=c, marker="*", s=170,
                edgecolor="k", zorder=5)
    ax2.plot(sol.t, sol.y[1], color=c, lw=2)
ax1.set_xlabel("cosmic time t [Gyr]"); ax1.set_ylabel(r"$M_\bullet$ [$M_\odot$]")
ax1.set_title("(a) the climb: one set of equations, three fates\n(stars = measured)")
ax1.legend(fontsize=8, loc="lower right"); ax1.grid(alpha=0.25)
ax2.axhline(A_EQ, ls=":", color="gray"); ax2.set_ylim(0, 1.05)
ax2.set_xlabel("cosmic time t [Gyr]"); ax2.set_ylabel(r"spin $a_*$")
ax2.set_title("(b) spin: relic freezes high, cluster spun down by mergers")
ax2.grid(alpha=0.25)
fig.suptitle("LMU V3.4 forward map -- environment selects the fate", y=1.02, fontsize=12)
fig.tight_layout()
fig.savefig("forward_map_three_galaxies.png", dpi=130, bbox_inches="tight")
print("\nplot saved.")
