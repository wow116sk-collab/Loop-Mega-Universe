# OPEN_PROBLEMS — the research map (V3.38 · updated 2026-12-27; measured numbers 2026-12-27)

LMU in its current state is a **map, not a finished theory**: a hybrid assembly of owned
mechanisms (CCC · Starobinsky/α-attractors · ekpyrotic smoothing · anomaly-inflation program)
wired into one cyclic picture, with every claim status-tagged and every dead-end kept.
This file is the outsider-facing index of **what is open, what would move it, and where to look**.
It contains no new physics — it condenses the internal ledgers for a reader arriving cold.

- **Single source of truth** for open-item status: [`review/LMU_SYNTHESIS_2026-07-07.md`](review/LMU_SYNTHESIS_2026-07-07.md)
- Claim-by-claim ledger (may say / may NOT say): [`review/PROOF_STATUS_LEDGER.md`](review/PROOF_STATUS_LEDGER.md)
- Pre-registered falsifiers (immutable): [doi.org/10.17605/OSF.IO/CN3B4](https://doi.org/10.17605/OSF.IO/CN3B4) · [`FALSIFIERS_preregistration_V3.28.pdf`](FALSIFIERS_preregistration_V3.28.pdf)

---

## 0. What already stands (NOT open — for contrast)

| Piece | Status | Where |
|---|---|---|
| CMB compatibility (n_s, A_s) via a standard α-attractor | **[fit]** — accommodation, not a prediction | ledger §1 |
| Entropy bookkeeping (S_BH, S_rad = 4/3·S_BH, ρ_S→0 with S_total↑; the finite 10¹²² ceiling is withdrawn since V3.33, because the floor is zero) | **[borrowed-standard / Fact-th\|cond]** | `code/lmu_entropy_ceiling.py`, `code/entropy_budget_clarify.py` |
| Matter ladder + empirical anchors (relic compilation, JWST over-massive BHs, GW231123, PTA background) | consistency layer, live-verified 2026-07 | README §Empirical anchors |
| The old "+3 spread" → reduced to the **standard flatness problem** (needs N_total ≈ 60–85 total e-folds; ACT DR6 already gives 69–81) | **verified 2026-07-08**; residue relocated to §2 below | `code/residual_flatness_accounting.py`, `code/residual_flatness_stress.py` |
| Falsifier framework F1–F6 | **pre-registered, immutable** | OSF DOI above |

---

## 1. The genuinely-LMU open problems

### 1.0 Since V3.36, unchanged in V3.38: what the chain still owes (governs 1a and 1b)

V3.36 joins the whole round in twelve links of formulas (`code/lmu_chain_psi.py`, `code/lmu_chain.py`; document, pages 1 to
20). The pile that flips is ~13 Earths of light dark grains ψ. Gaps that others have worked on are filled from print in the
front part, section E. What the chain still owes:

| Open | Status | What would settle it |
|---|---|---|
| **The excess of light grains**: one in 10⁸ has to be left when the rest vanish in pairs | `[Open]`; ways to make it are in print (Affleck & Dine 1985; Hertzberg & Karouby 2014; Cline, Puel & Toma 2020) | the size of the break of the charge on this plateau, worked out |
| **Where the light of the vanished grains goes** | `[Open]`; at most 2.9% of the heat may stay dark, else a go-between has to turn it into ordinary light (dark photon ~1 GeV: Cohen, Phalen, Pierce & Zurek 2010) | detectors at 5 GeV; the count of light particles in the first light |
| **Why the grain is so light (5.03 GeV)** and **what keeps its count** for 2×10²⁸ years | `[Hypo]`; candidates in print (weakly broken supersymmetry; a hidden gauge count: Krauss & Wilczek 1989, Batell 2011), at a price | a worked model that has both |
| **Piles that turn or crash** instead of falling in round | `[Open]`; a ball at rest is round enough by itself, with 200 to 10⁶ times to spare. Whether a crash gives a hole and no zone is estimated, not run | runs with full gravity of such a pile, with the flip in it (Gupt & Singh 2013 for the ceiling) |
| **How large and how dense the clumps are that reach U0** | `[Open]`; a thin pile as a whole gathers too slowly | the fate of small halos when the push has faded (Busha et al. 2003, 2005), run with ψ |
| **How long the hole lasts** | `[Hypo]`: the loop needs ~10⁵⁴ years. One disputed reading of loop quantum gravity opens a hole of dust after ~M², here ~10¹⁷ years (Husain, Kelly, Santacruz & Wilson-Ewing 2022; against: Fazzini, Rovelli & Soltani 2023), and that life fails two of the four things that the loop asks (`code/hole_life_conditions_check.py`) | the same sum with a plateau inside |
| The **ceiling and the flip** (loop quantum cosmology) | `[Hypo]`, untested by any measurement. Needed: a ceiling more than ~90 times above the plateau | quantum gravity |
| Is the inside, once still, **the same U0**? | `[Hypo]` (author). It has every mark of U0 and it cannot be checked from here | possibly nothing |
| The **push** and that it ends (it belongs to the zone; A is zero in U0); the **first energy** in U0 | `[Hypo]`. No push at all fails against DESI DR2 (`code/no_push_fit.py`) | DESI Y5 (F1) for the first; nothing known for the second |

Settled by the author and not open: that ours got the push that it has. Zones are separate, and each has its own. Also
settled (2026-12-26): the rule of the ladder L4 to L1, and that only grains or energy that nothing holds get into U0, a
black hole not before it has dissolved.

New with V3.38 (document, front part, F5 and F6; Part II, v3.38 note):

| Open | Status | What would settle it |
|---|---|---|
| **The push, fitted to the corrected supernova sets** of 2026 | owed; by a short sum field A is ~2.9 to 3.4σ from the data | the corrected tables, once they are public; then `code/push_fit.py` |
| **Was the push ever below w = −1?** For: DESI's wider study, Özülker et al. 2025. It may only look so: Dinda & Maartens 2025, Guedezounme et al. 2026, arXiv:2612.27368 | disputed; if it holds for a real field, field A falls (F1) | DESI Y5 |
| **Counts of far galaxies**: lopsided 2 to 4 times more than our motion gives | conflicts at 5.4σ, disputed; the standard account has it too | the SKA and Euclid counts |
| **One knock of 248 keV in LZ** | 2.6σ over all; ψ of 5 GeV cannot give it | more running time |

New with V3.37 (document, Part I §1; front part, B 13):

| Open | Status | What would settle it |
|---|---|---|
| **How flat is flat enough for U0?** The dent of a hole has no rim, and no place is without any pull | `[Open]`, no number yet | a criterion that goes by held or not held, worked out for a push that fades |
| **How heavy are the last holes?** If islands gather again after the push has ended, or if a hole eats all that its group holds, they may be heavier than the band of Part V (10¹⁰ to 10¹¹ Suns) | `[Open]`; for our group 1.4×10⁸ Suns is the least, 2.5×10¹² the most | how much of what is held is thrown off and how much falls in (stars: Adams & Laughlin 1997; ψ: not run) |
| **How many small L1s are there?** Bare holes that float alone are dark | `[Open]`, not counted | microlensing between the galaxies; runs of holes thrown out by mergers |
| **What share of grown galaxies has eaten?** 78 to 97% rests on simulations; very deep pictures show 5 or 6 of 8 spirals (31 to 93%) | [Fact-th\|cond] | deep pictures of a few hundred galaxies |

The *chance per flash* of 1b is not the owed number any more: in the main road a round pile that falls in starts a zone in
all 40 runs (`code/psi_chain_check.py`), and ~10¹⁵ clumps of the part that we see come far enough. The *wiring* of 1a is not
used by the chain; it stays with Penrose's rescaling, which is kept as the alternative and needs a de Sitter end that a
floor of zero does not give. The plateau of the chain is the T-model (author's decision, 2026-12-25). The reasons that 1a
gives for a plateau (R², trace anomaly) lead to the E-model and lend nothing to it.

### 1a. The wiring

**Claim:** ω — the prior aeon's CCC conformal factor Ω, made physical after the crossover — **is** the α-attractor inflaton, and the terminal flash deposits it on the plateau (not as a heavy "erebon").

**Status: `[Hypo → soft/favoured]`.** Four adversarial closure rounds (2026-07-08/09) established that this
**cannot be promoted to [Fact] by any local, dynamical, entropic, or geometric principle tried**:
least action · entropy production · aeon-map dynamics (Markwell–Stevens, area-preserving) ·
anomaly-amplitude · Yamabe/Lichnerowicz–York · trace anomaly on the Obata orbit ·
einselection · Landauer cost. The residual is **not a physical hole**: a conformal-diffeomorphism
zero-mode (gauge), one legitimately-free York initial datum (φ₂), and the field-wide amplitude input.

Two independent naturalness pushes favour the plateau reading: the hot-flash lock-out
(crossover blueshift ⇒ m_eff/H ~ 10⁻²¹–10⁻⁴⁵ ≪ 1 — too light to oscillate as matter at the flash)
and the anomaly's off-orbit isotropy penalty.

**What decides it: measurement, not derivation** — F4 (tensor band) and F5 (Hawking-point absence), §5.

| Needed expertise | Why |
|---|---|
| CMB B-mode experiment (Simons Observatory / LiteBIRD; CMB-S4 was ended in 2025) | the r-band 0.0018–0.009 is the decisive test |
| Conformal geometry / GR | only if you believe a selection principle was missed — read the dead-end log first (§7) |

**Where:** [`review/WIRING_closure_attempts_2026-07-09.md`](review/WIRING_closure_attempts_2026-07-09.md) ·
[`review/WIRING_bridge_2026-07-08.md`](review/WIRING_bridge_2026-07-08.md) · `code/wiring_*.py` (all runnable)

### 1b. The chance per flash (open since V3.31)

**Claim (author's decision, 2026-12-17):** every survivor evaporates and ends in one last flash — that is certain
(Hawking 1974). Whether that flash lights a new round is **not** certain: it may fail to catch. A flash that misses
leaves its energy waiting in U0 for a later flash from another hole. One try may fail; the loop rests on many tries.

**Status: `[Hypo]`, and the number is owed.** LMU has no value for the chance.

- A lone flash cannot light inflation by heat: with the ~8 g it needs still left it is ~6,400 times too cool, and once
  hot enough it has ~6,400 times too little energy (`code/gas_and_lighter_check.py`). So the trigger → plateau step
  stays part of the wiring (1a).
- Nearest published work: black holes as places where a new vacuum starts (Gregory, Moss & Withers 2014 — theirs goes
  *down* in energy, LMU needs *up*); the uphill rate, called extremely small (Farhi, Guth & Guven 1990); new
  universes out of nearly empty space, again and again (Carroll & Chen 2004).

| What it opens | What would settle it |
|---|---|
| Is the chance per flash above zero, and how large? | the seam calculation of §3, run for the trigger step |
| Can energy wait in U0 at all? **Half settled in V3.32:** the author fixes U0 as still (A_U0 = 0) and puts the tiny de Sitter ending in the zones only. That asks for patchy, very thin contents (mean density below ~10⁻²⁰⁷ kg/m³). Still open: how a zone with a tiny positive floor lets go of what it holds | a matching of a zone with a small positive floor to flat space around it |
| Does the quantum flip inside a closed pile of ~8 g run on into inflation, and how does a zone that U0 sees as a small black hole give itself back? (V3.32, ledger item N) | a collapse calculation beyond general relativity, with a lumpy pile. A patch that inflates is a black hole from outside in any case (Blau, Guendelman & Guth 1987). The named candidate (loop quantum cosmology) turns only specks of ~2×10⁻⁵ g in the open; at ~8 g the hole closes first (`code/pressure_flip_check.py`, `code/u0_pressure_check.py`) |
| How does cold light in U0 become fuel again, other than by falling into larger, colder holes? | a gathering mechanism for light in a still, thin space |
| A zone whose flash missed and that stays in a tiny de Sitter state: Boltzmann brains and recurrences have to be argued again there | the field-wide dispute over whether a quiet de Sitter state fluctuates (Boddy, Carroll & Pollack, against Dyson, Kleban & Susskind) |

**What the chance has to do (V3.32):** new zones draw on a shared pile of leftovers, so there is no fixed floor. Only for a single
line of zones with nothing left over must chance × flashes per zone exceed one, i.e. above ~18% for a zone started from ~8 g
(`code/u0_chain_check.py`, `code/u0_pool_check.py`, `code/u0_ready_check.py`).

**Where:** SSOT §2 · V3.31 and V3.32 revision entries in the `.tex` · ledger item (N)

---

## 2. The seam initial-condition family (the relocated residue)

Everything below is one family: *what exactly does the flash hand the new aeon?* All `[Hypo]`.

| Question | What is assumed today | What would settle it |
|---|---|---|
| Residual equation of state — is the hand-off really smooth homogeneous curvature (a⁻², w = −1/3), not shear/inhomogeneity (a⁻⁶, high Weyl)? | smoothness (WCH-aligned) | semiclassical / numerical-relativity model of the flash |
| Does the flash deliver **N_total ≈ 60–85** total e-folds (reheating-dependent minimum)? | yes (α-attractors generically give N_total ≫ 66) | a first-principles seam calculation (§3) |
| Flash **sparsity** — are survivors rare enough that neighbouring aeons stay horizon-exiled? | yes | survivor-population statistics |
| Survivor-mass distribution → aeon-lifetime distribution (t ∝ M³; mortality window M ≲ 10²² M_☉, above which T_H < T_dS and the survivor never evaporates) | realistic masses sit ~10 orders below the ceiling | BH population synthesis into the deep future |
| **Fertility** — does the new aeon mint a baryon asymmetry after reheating? (the seam erases any inherited B by e⁻³ᴺ; a B=0 aeon inflates and reheats normally but is *sterile*: annihilation to η~10⁻¹⁸, no stars → no SMBHs → no next survivor — the chain ends one generation later. The birth-side twin of the mortality window.) | yes, via a borrowed standard mechanism running in the hot plasma (leptogenesis · Affleck–Dine · spontaneous baryogenesis — owners and grading in [`review/LOG_post_3.27_2026-07-08.md`](review/LOG_post_3.27_2026-07-08.md) item 10); generic to every cyclic model, not LMU-specific | this decade's data, independent of LMU: ν δ_CP (DUNE/Hyper-K), 0νββ, ~5 GeV direct detection |

| Needed expertise | Where |
|---|---|
| numerical relativity · semiclassical gravity · BH population synthesis · baryogenesis / particle cosmology | `code/residual_flatness_accounting.py` · `code/residual_flatness_stress.py` · SSOT §5 |

---

## 3. The derivation gap (framework → theory)

The single biggest scientific gap. The document states what the seam **must** deliver
(necessary conditions); nobody — here or in the field — has the calculation that shows it **does**:

- **Input** (M_survivor, substrate state) → **output** (new-aeon initial conditions: amplitude A_s,
  spectrum, N_total). Absent. The trans-Planckian endpoint of evaporation sits directly under it (field-wide).
- **Amplitude:** the anomaly-induced route needs ~10¹¹–10¹³ light fields (Duff obstruction) —
  the scale remains an input, not a derivation. (`code/wiring_attemptD_amplitude.py`)

**Needed expertise:** QFT in curved spacetime · quantum gravity · numerical relativity.

---

## 4. The empirical gap: an LMU-unique positive observable

Honest accounting: **no measurement yet separates LMU from one-shot inflation + ΛCDM.**
F5's null separates LMU from bare CCC (and came out favourable, §5) — but ΛCDM predicts the
same absence. F4's band is α-attractor-generic, not LMU-specific. The closest unique handle
is F2 (BH-spin dichotomy), which is weak. This thinness is **by design** — the erase-type seam
that buys consistency also erases the evidence of cycling.

**Wanted:** any observable that distinguishes "this aeon had a predecessor" from "there was no
predecessor". **Needed expertise:** phenomenology · BH population synthesis.

---

## 5. Falsifier watch-lines (pre-registered; observational snapshot 2026-07)

| F | Pre-registered claim | Deciding data | Status (2026-07) |
|---|---|---|---|
| F1 | dark energy = canonical thawing quintessence; **no phantom crossing** | DESI Y5 | pending; DR2 consistent so far |
| F2 | BH-spin dichotomy (isolated relics high, BCG centres low) | spin populations | open — needs population studies |
| F3 | *(retired)* | — | retired |
| F4 | tensor band **r ≈ 0.0018–0.009** | Simons Observatory (0.0012 by 2035, forecast) · LiteBIRD (δr < 0.002, new plan) | r < 0.034 (2025 combined bound); the band becomes decisive next decade. The chain of V3.36 forecasts r = 0.0039–0.0043 inside it. The tilt fits at 1.9σ without DESI's distances and presses at 3.6σ with them; that step closes if field A sets the mass of dark matter `[Hypo]`, and F1 would then need a second test beside it (document, Part VII, "The tilt taken apart") |
| F5 | **absence** of CCC-style Hawking points / concentric low-variance circles | CMB statistics | 2023–24 reanalyses of the 2018 claim find **no significant signal** — consistent with F5 (note: shared with ΛCDM; see arXiv:2208.06021 and follow-ups) |
| F6 | tiny-**positive**-de-Sitter endgame (V_min > 0) | future DE / CMB data | watch-line. Since V3.33 LMU takes the floor as exactly zero (author), so the prediction is withdrawn and only the falsifying line is left, a model change logged before the data; a confirmed V_min < 0 (future-AdS) kills the model as registered — no re-tuning |

Thresholds are **immutable** (OSF registration above). Argue with data, not with edits.

*Label-scope note (2026-07-12): the pre-registration's internal-label mapping note ("the document's internal F-labels differ — e.g. its internal 'F4' is the Hawking-point test = F5 here") applies only to pre-3.26 tex strata; from the 3.26 revision entries onward the tex uses this public F-numbering (F4 = tensor band, F5 = Hawking-point absence).*

---

## 6. Field-wide problems LMU shares (NOT LMU-specific — do not re-list as LMU knots)

The Λ value (cosmological-constant problem) · de Sitter stability / swampland ·
the measure on an infinite substrate (not formalized; since V3.31 a certain relighting no longer softens it, because "many tries" has to be counted) ·
α = 1 uniqueness (closed only to EFT-naturalness) · the evaporation endpoint / information.
The chance per flash (§1b) is **not** in this list: it is LMU's own.
See [`review/PROOF_STATUS_LEDGER.md`](review/PROOF_STATUS_LEDGER.md) §2 and SSOT §5.3.

---

## 7. Dead-ends (kept on purpose)

Tried-and-failed routes are retained so nobody re-digs the same holes:

- Part VIII dead-ends inside the main document (C1 …).
- Four adversarial wiring-closure rounds (2026-07-08/09) with runnable scripts:
  least action, entropy production, aeon-map, amplitude, Yamabe, anomaly-on-orbit,
  einselection, Landauer — all logged with verdicts in
  [`review/WIRING_closure_attempts_2026-07-09.md`](review/WIRING_closure_attempts_2026-07-09.md).

- U0-collapse birth ideas of 2026-11-15 — in-space infall as the expansion, pile-collapse or
  heat-then-bang ignition, a conversion front into a still arena, doughnut spin as the engine,
  photon-pile electrons: verdicts (re-entered dead-ends + eight new ones) in LOG item 18 of
  [`review/LOG_post_3.27_2026-07-08.md`](review/LOG_post_3.27_2026-07-08.md); numbers in
  `code/u0_collapse_checks.py`, `code/u0_photon_neutrino_checks.py`. In the main document since V3.32: the eight new ones
  as E1–E7 (two share a row). The re-entered ones (pile-collapse and heat-then-bang ignition, doughnut spin,
  photon-pile electrons among them) stay under the older entries they ran into, listed in LOG item 18, section A.
- Dead-ends of 2026-12-17 (E8–E20, Part VIII, V3.32) — tired light, a falling giant lump, energy waiting inside a zone,
  one flash lighting inflation by heat, unselected quantum outcomes as steady dark energy, an evenly filled still U0,
  a first pile that waited for ever or stood alone, a one-to-one line of zones, returning more or less than was taken,
  ordinary pressure, and the quantum flip in the open. Reasons in [`review/KEYWORD_LOG.md`](review/KEYWORD_LOG.md), topics 23–40.
- Dead-ends of 2026-12-21 to 2026-12-25 (E21–E66, Part VIII, V3.33 to V3.36) — among them: a fire spreading through the light in
  U0, a cold thing bursting inside still space, light evening itself out, light of dead holes as food, and loose quanta settling into
  one state late. E47 is open again. E56 to E62 are the editor's own errors. Short form:
  [`review/SUMMARY_AND_DEADLOG_2026-12-24.md`](review/SUMMARY_AND_DEADLOG_2026-12-24.md).

If you are about to try a selection principle on the wiring — **read that log first.**

---

## 8. Superseded-layer guard (for readers of older strata)

Older text still visible in the body and logs that is **no longer the current reading**:

1. *de Sitter stability / P>0 / V_min = 0 as LMU-specific items* → since V3.27 these are
   **field-wide**, not LMU closure-blockers (the reset assumes no metastable minimum and no decay of de Sitter).
2. *the "+3 spread" as "63 orders short in 57 e-folds" (k≈5)* → an **epoch-mismatch artifact**;
   re-derived 2026-07-08 as the standard flatness problem (§0, §2).
3. *ignition as Coleman–De Luccia nucleation from a metastable Φ_gen false vacuum* →
   retained in the body as an earlier stratum; the current reading (V3.27+) needs
   **no metastable barrier and no tunnelling** — the flash acts on a field already on the plateau.
4. *the last flash relights for certain ("deterministic flash", V3.27–V3.30)* → since V3.31 the evaporation and the
   flash are certain, the relighting is a chance per flash (§1b).
5. *U0 as a slowly expanding dust background, or as ending in a tiny de Sitter state; "no global beginning"* → since V3.32
   U0 does not expand, both readings belong to the zones, and there was a beginning that cannot be found.
6. *a tiny positive floor / tiny de Sitter ending of a zone (V3.27–V3.32)* → since V3.33 the floor is exactly zero, for U0 by
   the author's decision and for a zone because its push decays in the end.
7. *"in equals out" rules out growth inside a zone; the food of our zone is the matter that we see (V3.34)* → both withdrawn in
   V3.35 as the editor's errors. The books are those of U0, and they balance whatever is made inside.
8. *a seed of ~8 g lit by a flash, against a whole pile that flips* → since V3.36 two points: the pile gives way at ~13 Earths; the
   author's critical point is a density, which a dying hole passes at 8.3 g. (V3.35 had them as one, at ~9.4 g.)

Authority order: `review/LMU_SYNTHESIS_2026-07-07.md` → this file → older body text.

---

## 9. Contributing

Fork it, open an issue, or take any row above — each names the expertise it needs.
The useful contribution modes, in order: (a) the seam calculation (§3), (b) an LMU-unique
observable (§4), (c) data on any watch-line (§5), (d) a proof that one of the dead-ends
in §7 was closed wrongly.

*Author of the framework: Pitarn Rungsiyapornratana. Map assembled 2026-07-10, updated 2026-07-11 alongside v3.29; §2 fertility row added 2026-07-17; §1b, §6 and §8 updated 2026-12-17 alongside V3.31 and V3.32; §1.0 added and §0, §5, §7, §8 updated 2026-12-24 alongside V3.35.*
