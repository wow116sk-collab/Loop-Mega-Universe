# Changelog

Public-deposit milestones for the **Loop Mega Universe (LMU)**.
Dates are `YYYY-MM-DD`. The consolidated `.tex` is the source of truth; this file
records deposit events, not the document's internal revision history (that lives in
the `.tex`).

---

## v3.38 — 2026-12-27

Measured numbers brought up to date, and the powder tail. No equation, chain number, axiom or falsifier
threshold changed.

- **The whole file read against the latest measurements.** The table against measurement (front part, F5)
  goes from 34 to 38 rows: 27 fit, 3 press, 3 conflict, 2 are open, 2 were put in, 1 is two measurements
  that press on each other.
- **New rows:** counts of far radio galaxies and quasars, lopsided 3.67 ± 0.49 times more than our motion
  gives (conflicts at 5.4σ, disputed); how clumped matter is (0.802 against 0.789 ± 0.012 and 0.815; fits);
  one odd knock of 248 keV in LZ (2.6σ over all; ψ of 5 GeV cannot give it); a claimed glow of dark matter
  near 20 GeV (open).
- **Several sources in place of one:** helium, the oldest stars, the expansion rate (three ways without a
  ladder), knocks between dark grains, whether the expansion speeds up now, the hole of NGC 1277.
- **New table:** what each way of measuring takes for granted, and whether LMU grants it. Lensed quasars,
  read with field A, give 70.3 and not 71.1.
- **Notes in the older parts (append-only):** the supernova sets corrected in 2026, which put field A at
  ~2.9 to 3.4σ from the data; the dispute about w < −1; CMB-S4 ended, so F4 will be decided in the middle
  of the 2030s; the spin of M87; an early meal of our galaxy.
- **Replaced:** "clusters allow 0.2 to 1 cm²/g"; a life of dark matter above 1.6e11 years (now 2.5e11);
  0.47 cm²/g as the one limit on knocks; 12.0 ± 0.5 as the one age of an old star; NGC 1277 as 1,140 times
  our hole (now 600 to 1,140); QSO1 by its direct weighing of 2026.
- **The powder tail (author, 26 December 2026)** in Part I, §1, beside the stalk of grass: the powder at the
  end pulls on itself, holds together, and is off. The brake is the push, field A.
- **Owed:** the direct fit of the push with the corrected supernova sets, whose tables are not public yet.
- 177 pages; 3 new scripts; `code/verify_all.py --tex --full`: ALL PASS. V3.37 kept as the rollback point.

## v3.37 — 2026-12-26

The ladder in words, and every kind of galaxy on it. No equation, chain number, axiom or falsifier
threshold changed.

- **Put back:** the pages of V3.4 that say which kind of galaxy sits on which rung. They were left out
  when V3.5 was made from the mathematical modules, with only a pointer in their place; of 39 points
  looked for, 20 had no trace in V3.36. The author found the gap and ruled on every open point the same day.
- **The rule (author).** A galaxy is placed by the hole in its middle and by who has eaten whom, not by
  shape or weight. L4: no hole, unborn or a carcass. L3: has its hole and has not eaten, or is being
  eaten. L2: has eaten, through every later meal; our galaxy too. L1: has stopped eating, alone, pulled
  by nobody; any size, any number.
- **The way to L1 (author's picture):** a stalk of grass in full flower, carried at a run. The flowers
  at the tip come off and stay behind until each is alone. The torn tail goes back to U0 piece by
  piece, and the head last.
- **Held against the sky** (`code/ladder_against_the_sky_check.py`): of 32 kinds of galaxy 29 find one
  rung, none finds two, 3 cannot be placed because their hole or their meals are not known. "Most sit on
  L2" holds for grown galaxies (78 to 97%; the share rests on simulations, while direct pictures show 5
  or 6 of 8). With the tiny ones counted, most heads are L4. Small meals have to count.
- **What gets into U0 (author):** grains or energy that nothing holds any more. A black hole is still
  part of its zone until it has dissolved. Dead end E40, "the gate is the push, not the mass", was the
  editor's verdict and is taken back for holes. A zone now ends with its last hole and not with its push.
  (`code/hole_is_still_u1_check.py`, `code/come_off_or_held_check.py`)
- **Corrected:** Sgr A* stood on L3, it is L2; NGC 1277 was called isolated, it lies in the Perseus
  cluster; A2261 (its hole has not been found) and TON 618 (its galaxy cannot be seen) no longer count as
  L2; NGC 4395 is L3 and not a "stuck L4". The 6e91 years of our own last hole are the least and not the value.
- **What it opens:** if islands gather again after the push has ended, the greatest last holes may be
  heavier than the band of Part V; how flat is flat enough for U0 has no number.
- STORY, ABOUT_AND_TAGS and the companion draft brought in line with the rule.
- 173 pages; 7 new scripts; `code/verify_all.py --tex --full`: ALL PASS. V3.36 kept as the rollback point.

## v3.36 — 2026-12-25

The light grain all along the chain. No falsifier threshold changed. One choice of the model
changed: what the pile is made of (the author decided that the light dark grain ψ is a boson).

- **The clash of 3.35 is gone.** There the quanta of the plateau field had to vanish at the burst
  and to last 2e55 years in cold balls. Now the heavy field vanishes and a light grain (5.03 GeV)
  lasts; pressed hard enough, the light grains make the heavy quanta anew. Bridge 1 closes on paper.
- **C3 to C8 written anew**, with one script for the round (`code/lmu_chain_psi.py`) and one set of
  numbers worked through: a clump of a million Suns gathers in 2e28 years, its middle gives way at
  8.0e25 kg (13 Earths), the hole is 24 cm across and lasts 1.3e54 years. 40 of 40 runs of the main
  road reach the plateau, 25 of 25 at the worked numbers, 53 of 82 over all clumps, pushes and
  bursts tried.
- **What no longer carries the chain** (listed in the front part, C): the 9.4 g ball, the tiny hole
  that is gone at once, balls left over from the burst that meet by chance, the least size of ~9 g.
  The author's critical point, a density, stays with his last flash at 8.3 g.
- **Section E, ten gaps filled from print** (the author's rule: where someone has worked out a blind
  spot, take it in and do not guess): the excess, where its light goes, why the grain is light, what
  keeps its count, a fall that is not round, an opaque middle and what the hole eats, the life of
  the hole, clumps left behind, a push without an energy, what lifts field A. Each with its owner.
- **No push at all, held against the data** (E65): the lagging of dense places (timescape, Wiltshire
  2007) in the place of field A gives chi-squared 59.5 against 10.3 for DESI DR2 alone, and is worse
  by 242 to 310 with the first light. Field A stays. (`code/no_push_fit.py`) What flows in at the
  mouth of the hole does not push the zone on either (E66; `code/flow_from_the_mouth_check.py`).
- **Field A is zero in U0, and every zone has its own** (author). What can lift it in a zone, and how
  far zones may differ: `code/a_from_zero_check.py`, `code/a_per_zone_check.py`.
- **What the loop asks of the life of the hole** (the author's question): four things, and only the
  long life meets them all. A hole with a zone in it that opened after ~1e17 years would break the
  loop; it is now listed under what would break the chain. (`code/hole_life_conditions_check.py`)
- **Two outside reviews of 3.35**, each point checked before it was taken in: two figures of Part II
  drawn again (`code/afield_figures.py`), one with a corrected caption (an exponential push this flat
  never ends); the wiring figure marked as V3.4; neutrino masses said to count against field A; a line
  that says what the fits are worth (26 of 34, most of them shared with the standard account).
- **What it costs:** a dark grain whose weight is put in, a debt on why it is so light and what keeps
  its count, an excess of one in 1e8, and a hole that lasts 1e54 years in the place of a flash.
- **Forecast** inside the unchanged band of F4: r = 0.0039 to 0.0043, n_s = 0.9618 to 0.9634.
- 164 pages; 8 new scripts; `code/verify_all.py --tex --full`: ALL PASS. V3.35 kept as the rollback
  point.

## v3.35 — 2026-12-24

Covers 3.33, 3.34 and 3.35, all of the same day. 3.33 and 3.34 were working steps and are
not deposited on their own; their entries are in the document's revision history. No
falsifier threshold changed. Two choices of the model changed: the floor (3.33) and the
joint between two rounds (3.34, 3.35).

**3.35, the loop in formulas** (the author asked for every step to be joined to the next)

- **Pages 1 to 13 are complete in themselves:** the round, twelve links in which the result
  of one is the start of the next, a check that the round closes, a book of all other
  formulas with owners and scripts, and a table against 33 measured things.
- **The critical point has a number**, from the strength of the ripples in the first light:
  9.4 g for a cold ball in one state, 8.3 g for a dying hole.
- **New runs:** the greatest mass of the ball (0.579 in place of Kaup's 0.633 for a free
  field); the flip (40 of 40 runs reach the plateau); the push fitted directly to DESI DR2,
  the first light and four supernova sets (m = 0.8 H0 within 1.1 sigma of the best in all
  five fits).
- **Forecast inside the unchanged band of F4:** r = 0.0041 to 0.0043, n_s = 0.9618 to 0.9624.
- **The plateau is the T-model, for the whole file** (author's decision, 2026-12-25, after the
  first upload of 3.35): V = V0 tanh^2(|phi|/sqrt6 M_P). It replaces the E-model named in 3.31.
  The ball is large enough to start a zone with it (1.14 times the least patch) and not with the
  E-model (0.51). Among T-models this asks for alpha of at least 0.80, r of at least 0.0034. The
  reasons of 3.27 for a plateau (R^2, trace anomaly) lead to the E-model and stay with the
  alternative road. No number of the chain changes. (`code/plateau_family_check.py`)
- **The tilt taken apart** (author's question, 2026-12-25; Part VII, summary in F6): the step from
  0.974 to 0.968 comes from the galaxy distances through dark matter of constant mass, and closes
  if field A sets that mass [Hypothesis]; whole fits of this kind in print give 0.963 to 0.964
  (Gomez-Valent, Zheng & Amendola 2026). The step from 0.968 to 0.962 is the chain's own, 1.9
  sigma. No number of the chain and no falsifier changes; F1 would need a second test beside it
  [Open]. (`code/tilt_from_974_to_962_check.py`)
- **When an idea may be closed; the label [Bridge]** (2026-12-25, Part 0): only by a measurement,
  by a number worked out from measurements, or by breaking inside itself. Now for every dead end,
  not only those from E21 on. No idea had been closed for mere lack of evidence, but four old
  reasons had lapsed: C2 and C5 (3) are ties, C4 (c) is open again as the road of the front part,
  E36 stays closed for another reason. "A hole leaves nothing" goes from Fact to Fact-theory.
- **Known clash, now said in the text:** the quanta of the first field cannot both vanish at the
  burst and last 2e55 years in cold balls (Part 0, bridge 1). [Open]; a candidate mechanism has been
  computed since (light grains that are bosons and push one another; bridge 1, keyword log, topics
  75 and 80) and is not yet part of the chain. (`code/two_waves_handover_check.py`)
- **How the pile forms is back in the text** (at the author's word, 2026-12-25): loose remains gather
  in U0 like scraps of paper on water until the pile is too dense to hold. The editor had lost it
  twice: V3.5 left out section 12.4 of V3.4 and kept only a pointer to it, and 3.35 as first issued
  put balls that meet in the place of the gathering step of 3.34 without saying so. Now in the front
  part, under C4 with numbers, in Part III (12.4 restored), bridge 1 and the table of owners. No
  number of C1 to C12 and no falsifier changes. (`code/paper_on_water_check.py`)
- **The numbers of that gathering corrected, and two more pictures of the author** (2026-12-25, in the
  afternoon). The push that holds a ball up also makes its grains knock, which the editor had left out:
  clumps gather in 1e22 to 1e37 years and not in 1e68 to 1e74, the middle can be warm, and a life of
  1e41 years is long enough. New under C4: how a full ball gets past its limit; what two or three balls
  do when they meet, as black holes do (author); that a hole gives back what it takes, as light (author);
  how often loose clumps meet. Keyword log, topics 82 to 85, error 43. Five new scripts. No number of
  C1 to C12 and no falsifier changes.
- **Layout:** lines that ran past the right margin on eleven pages, on five of them off the paper
  (some since 3.29), are set anew without a change of wording.
- **Withdrawn, the editor's errors of 3.34** (E59 to E62): that "in equals out" forbids growth
  inside a zone; that the food of our zone is the matter that we see (wrong by 7e6 to 1e20);
  that the whole pile has to be even; that one kind of particle gives zones of one size.
- **Not in agreement with measurement:** the local expansion rate (7.5 sigma; 6.2 with a
  constant push, where two measurements contradict each other); lithium, as for every hot
  start; the tilt once DESI's distances are added (3.6 sigma); curvature (2.1 sigma).
- **Chosen, not derived:** ceiling, plateau field with a kept charge, cold balls left over
  from the burst, the still inside as the same U0, the push and its end, the first energy.

**3.34**: a front part that governs older passages; the pile that flips; zones of every age
and births apart from deaths; disorder makes the time of U0 run; blind spots against the
latest data; the fork-5 box withdrawn; "certain" evaporation reads "expected in theory";
q0 = -0.44 for the pinned field; dead-ends E49 to E58; index of scripts.

**3.33**: audit of 3.32. The floor is exactly zero (author's decision): the floor of
(2.3 meV)^4 was 1.10 times all the dark energy of today and left the field nothing to roll
with. The finite entropy ceiling of ~1e122 and the prediction of F6 are withdrawn; the
falsifying line of F6 stays; logged as a model change made before the data, the frozen
pre-registration is not touched. "Dark energy" is a name in this file, not a finding.
In-plane kick added to the recoil formula, ejection column computed again. "Closer to the
data than LCDM" was true by construction: 1.4 to 2.9 sigma for one extra parameter. Rings
that cross in U0. Supplement on how the holes move and on the edge of sight. Dead-ends E21
to E48.

- **Scripts:** 67 new in `code/`, 13 of them recovered from the project archive. The document
  names 106; 98 are here, 8 of June 2026 were never kept.
- **Companion files** synced: README, CITATION, OPEN_PROBLEMS, ABOUT_AND_TAGS, CLAUDE.md,
  `review/LMU_SYNTHESIS_2026-07-07.md`, `review/PROOF_STATUS_LEDGER.md`,
  `review/KEYWORD_LOG.md` (topics 57 to 85). New: `review/SUMMARY_AND_DEADLOG_2026-12-24.md`.
  STORY.md still tells V3.28 and says so.
- Checks: `verify_all.py --tex --full` ALL PASS; XeLaTeX 0 errors, 156 pp.

## v3.32 — 2026-12-17

Additions only: every sentence of V3.31 is still there. No equation, number, axiom or
falsifier threshold changed. Based on the author's answers of 2026-12-17, his closed-box
test of 2026-06-24, and a check of the V3.32 handoff.

- **U0 does not expand** (author's decision): flat, still, rippled by what falls into it.
  The dust background and the tiny de Sitter ending now belong to the zones. One wording
  of F6 ("not to zero") is said of our own zone; its falsifying line (V_min < 0) stays.
  Logged as a model change made before the data; the frozen pre-registration is not touched.
- **A beginning that cannot be found** replaces ledger item (H), "no global beginning".
- **Everything returns in full, and never more than was taken**; new zones draw on a
  **shared pile**; what is ripe goes first; the limits of the chance per flash are stated.
- **Pressure**: ordinary pressure reaches at most 84% of the patch that can inflate; the
  quantum flip (loop quantum cosmology) is a named candidate for turning its net weight
  (energy plus three times the pressure) negative, with two computed limits. A patch that
  inflates is a black hole seen from U0 in any case. New open item **(N)**: what waits in U0 and what makes it catch.
- **A real object at every rung**: table restored from V3.4, with heavy seeds (a simulation),
  CW-LRD-z10 (provisional) and the pair MG B2016+112. "Network, not a staircase" restored.
- **Correction**: Massonneau et al. 2023 was cited as support for growth above the Eddington
  limit; it finds that jets stop it. Chon 2026 / Caleno 2026 added as a pair.
- **Dead-end log**: E1–E20 in Part VIII. E1–E7 (2026-11-15) had been in the working log
  only; E8–E20 are of 2026-12-17. Each row gives the idea, what closes it (a number
  where there is one), and what is left.
- DES-Dovekie errors added (w0 = −0.803 ± 0.054, wa = −0.72 ± 0.21).
- Keyword log topics 30–40; twelve new scripts in `code/`.
- Checks: `verify_all.py --tex --full` ALL PASS; XeLaTeX 0 errors, 118 pp.

## v3.31 — 2026-12-17

Text sync. No equation, number, axiom, or falsifier changed; one status goes down.

- **The last flash may fail to catch** (author's decision, 2026-12-17). Evaporation and
  flash stay certain; the relighting is now a chance per flash [Hypothesis], and LMU owes
  that number. Four append-only notes in the `.tex`; the older "deterministic" wording is
  kept. Consequences listed in the revision entry (3.30 → 3.31), including two arguments
  that must be made again for a zone whose flash missed (Boltzmann brains, recurrence).
- **Open joint 2** marked as superseded: V_min = 0 has not been LMU's position since 3.27.
- **Potential family named**: the α = 1 plateau is the α-attractor E-model (Starobinsky).
- Title-page date corrected (3.30 still printed 3.29's).
- `README.md`, `CITATION.cff`, `OPEN_PROBLEMS.md` (new §1b), `ABOUT_AND_TAGS.md`,
  `CLAUDE.md`, `review/PROOF_STATUS_LEDGER.md` (falsifiers F1–F6, not F1–F4) and
  `review/LMU_SYNTHESIS_2026-07-07.md` synced.
- Still with the old "deterministic" wording: older review notes; the pre-registration
  file is frozen and not touched.
- Checks: `verify_all.py --tex --full` ALL PASS; XeLaTeX 0 errors, 112 pp.

## v3.30 — 2026-11-01

Naming fix only. No equation, number, axiom, falsifier, or epistemic tag changed.

- **L0 → U0** throughout the consolidated `.tex` (178 places: 173 `L0`, 5 `L_0` →
  `U_0`, incl. subscripts E_U0, V_U0, s_U0). Reason (author): "L0" read as one more
  rung of the L4→L1 black-hole ladder; U0 is the arena itself, not a black hole.
  Ladder labels L4–L1 unchanged.
- A one-line **[v3.30 naming note]** after the reading rules, and a full revision-history
  entry (3.29 → 3.30) inside the `.tex`.
- Kept on purpose: file names that still carry "L0"
  (`LMU_L0_closed_box_bounce_SESSION_HANDOFF.md`, `review/L0_SHALLOW_WELL_accumulation.md`,
  `LMU_terminology_L1_vs_L0lump_vs_childPBH_2026-06-26.md`) and journal article numbers
  (PRD L061304, PRR L022047).
- Open (cosmetic): `l1_zoo_fates.png`, `lmu_v321_loop_cascade.png`,
  `endgame_three_floors.png` still show "L0" as baked-in text; repository notes and
  `code/` outside the `.tex` still use "L0".
- Checks: diff vs 3.29 = renamed lines + version macro + note + entry only;
  `verify_all.py --tex` ALL PASS; XeLaTeX 0 errors, 110 pp.

## v3.29 — 2026-07-11

Release consolidation of the post-3.28 run (all append-only revision entries in
the `.tex`, gathered under one version). No new equation, axiom, or falsifier;
net open-item status unchanged from 3.28 (one linked IC question — the wiring),
now with its non-closability *explained* and its decision points named.

- **Wiring closure attempts, rounds 1–4** (adversarially verified): the wiring
  (ω = prior aeon's conformal factor = α-attractor inflaton) is **not promotable
  to [Fact] by principle** — least action, entropy production, the aeon map,
  amplitude, Yamabe/Lichnerowicz–York, the trace anomaly on the Obata orbit,
  einselection and Landauer all fail for the same structural reason: the
  residual is a conformal-diffeomorphism zero-mode (gauge) + one free York
  datum (φ₂) + the field-wide amplitude — not a physical hole. Plateau stays
  *favoured* (hot-flash lock-out; anomaly isotropy penalty); measurement decides
  (F4/F5). Log: `review/WIRING_closure_attempts_2026-07-09.md`; scripts
  `code/wiring_*.py`.
- **NEW: the τ_aeon entropic-clock layer** [Hypo, wiring-only]: the aeon's
  internal time = accumulated **coarse-grained** entropy flow of its own ledger
  (coarse-grained pinned against the Page-curve trap). Energy = sawtooth, time =
  staircase; pre-bang closed form τ(t)=τ_max[1−(1−t/t_ev)^(2/3)] — finite in τ,
  crescendo into the flash, flash→hot-bang one thick tick; the identity
  w=−1 ⟺ undiluting ⟺ timeless compresses cold→hot to one line; explains why
  F4/F5 are the only two observational windows (Landauer records argument).
  Ownership swept twice (34 agents, ~90 papers, batch-verified): unoccupied
  among cosmological models; nearest neighbours cited (Barontini PRR 8 L022047
  2026 = lab precedent; Weberszpil–Sotolongo-Costa IJTP 65:15 2026; Martyushev
  & Shaiapin 2016; Bojowald–Tavakol 2008). Moves no falsifier; independent of
  the ω=inflaton knot. Files: `review/ENTROPIC_TIME_bridge_2026-07-11.md`,
  `review/ENTROPIC_TIME_ownership_2026-07-11.md`,
  `code/entropic_time_vs_energy_seam.py`.
- **Observational snapshot** (stable parts): r < 0.034 (2025 combined) tightening
  toward the decisive LiteBIRD/CMB-S4 range for the F4 band; ACT DR6 n_s
  consistent with the plateau; Hawking-point 2023–24 reanalyses find no
  significant signal — consistent with F5 (shared with ΛCDM).
- **Relic-discrimination criteria** pinned (crossed vs freshly-made):
  statistics-vs-template, causal-correlation excess (weak alone), formation-
  history mismatch (F2's spin tag), seam write-budget (WCH ⇒ ~zero structure
  crosses) — a confirmed structured crossing would *falsify* LMU (F5 axis).
- **Repo research layer:** `OPEN_PROBLEMS.md` (outsider-facing map + superseded-
  layer guard), `review/PROOF_STATUS_LEDGER.md` §2/§4 synced, OSF falsifier
  pre-registration cross-linked (DOI 10.17605/OSF.IO/CN3B4).

---

## v3.28 — 2026-07-08

Release consolidation of the post-3.27 run (all append-only revision entries in
the `.tex`, gathered under one version). No new equation, axiom, or falsifier;
net epistemic direction down (open items reduced/localized); the Planck spine
(N=57, r=0.0037) stays the reference.

- **CEAW reinstated** as an in-aeon, descent-side L2 **state-diagnostic** (Cosmic
  Entropy Acoustic Waves; present in V3.4 §12.1.4, trimmed in the 3.4→3.27
  consolidation) — stress-tested and repaired to fuel-state-discriminated +
  population-statistical; a consistency re-check, *not* a growth knob or a
  reset-joint item. (`code/ceaw_*.py`, `review/CEAW_L2_diagnostic.md`.)
- **External-cosmology refresh (2024–2026)** folded in as *drift records*, tagged
  at true level: ACT DR6 / SPT-3G n_s up ~1.5–2σ (recompute N, r — LMU still
  passes); the negative-Σmν anomaly (favourable to evolving DE); CCBH strengthened
  but scoped off; DESI DR2 phantom crossing sharpening F1. No hard contradiction.
  (`review/EXTERNAL_COSMOLOGY_2026-07-08.md`.)
- **ACT-tension resolution:** an extended α-attractor (modified reheating / a
  δ-deformation) removes the plateau-vs-ACT tension — borrowed, at the cost of one
  tuned parameter; field-wide, not LMU-specific. (`code/act_alpha_extension.py`.)
- **Wiring bridge tightened + selection argument:** ω = the prior aeon's CCC
  conformal factor Ω = the α-attractor inflaton is demarcated to one irreducible
  line, now **naturalness-favoured** (trace anomaly → Starobinsky plateau + a
  massless-early scalar = inflaton, not the erebon mass): [Hypo] → **[Hypo→soft/
  favoured]**. (`review/WIRING_bridge_2026-07-08.md`.)
- **The "+3 spread" re-derived to the standard flatness problem** (verified,
  SURVIVES-WITH-CAVEATS): the old "residual energy must reach the floor within 57
  e-folds / 63 orders short" was an **epoch-mismatch bookkeeping artifact**;
  correct accounting (curvature fraction Ω_k, diluted to today) makes it the
  standard flatness problem, solved by N_total ≈ 60–85 total e-folds. Its residue
  (the residual's equation of state + flash e-fold delivery) is **relocated into
  the wiring's flash→plateau IC family** — a reduction, not a closure.
  (`code/residual_flatness_accounting.py`, `code/residual_flatness_stress.py`.)
- **Net open-item status:** the LMU-specific gaps collapse to **one linked
  initial-condition question** — the flash→plateau wiring (now [Hypo→soft/
  favoured], carrying item-1's relocated residue). Closing it is CCC's own
  field-wide "fix Ω uniquely" problem (Tod 2023) — inherited, not created; nobody
  has closed it. SSOT: `review/LMU_SYNTHESIS_2026-07-07.md`; run log:
  `review/LOG_post_3.27_2026-07-08.md`.

Files: `LMU_V3_28_consolidated.tex`, `LMU_V3_28_consolidated.pdf` (108 pp, 0
errors, XeLaTeX ×2; 22 figures, unchanged set). `LMU_V3_27_consolidated.*`
retained as the rollback point (`LMU_V3_26_consolidated.*` older rollback).
`code/verify_all.py` still ALL PASS (spine unchanged).

---

## v3.27 — 2026-07-07

Deterministic-flash reset + doc-consistency deposit. The reset joint is re-read
as a *deterministic flash* (the survivor's evaporation is certain → its terminal
flash triggers a field already on the α-attractor plateau), superseding the 3.26
"Volovik/P>0 collapse" reading:

- **Reset = deterministic flash, not a probabilistic decay.** No metastable
  barrier, no tunnelling. Supersedes the 3.26 open-joint (ii)(b) collapse into
  "is de Sitter stable?"; the 3.26 (ii)(a) result (V_min≠0 via quintessence)
  still stands.
- **Endgame chosen = tiny nonzero de Sitter** (V_min = ρ_Λ = (2.3 meV)⁴,
  anchored to the measured Λ) → finite horizon ceiling S = A/4G ~ 10¹²²;
  supersedes the Part II "V_min=0 / asymptotic Minkowski / infinite ceiling"
  wording.
- **LMU-specific open items reduced to exactly two:** the "+3" spread [soft] and
  the ω=inflaton wiring [Hypo]. de Sitter stability / swampland / P>0 / V_min=0
  reframed as field-wide questions LMU shares, not LMU closure-blockers.
- **Doc-loop fix:** `review/LMU_SYNTHESIS_2026-07-07.md` named the single source
  of truth for open-item status; JOINT2 / PROOF_STATUS_LEDGER / LMU_SYNTHESIS
  corrected; six older review records banner-marked as superseded layers; a
  standing rule added to the working-rules file.
- Split into its own file; V3.26 kept pristine as a rollback point.

Files: `LMU_V3_27_consolidated.tex`, `LMU_V3_27_consolidated.pdf` (105 pp, 0
errors, XeLaTeX ×2; 22 figures, unchanged set). `LMU_V3_26_consolidated.*`
retained as the previous version. No new equation, axiom, or falsifier.

---

## v3.26 — 2026-07-04

External-review + adjudication deposit. A full document review (136 verified
findings; raw ledger in `findings_raw.md`) was adjudicated across rulings
R1–R29 (records in `/review`) and applied with rerun verification:

- PDF link plumbing repaired (hyperref anchors made part-unique; the V3.25
  build reused destination names across parts, so TOC clicks landed in
  Part I). Page count 104 → 103 after the revision-history small-print
  group repair.
- ε_DESI = 4.6×10⁻² (chain covariance, V3.8 pull) adopted body-wide;
  N_Q = 9.03×10¹²¹ at the new threshold (rerun-verified changeset in `/review`).
- M87* spin status adjudicated [Open — contested]: Drew et al. 2025 (ApJL 984
  L31, Doppler beaming, lower limit) vs Wong et al. 2025 (polarimetry).
- Verification suite deposited: `code/verify_all.py` + `code/lmu_endgame_repro.py`.
- Metadata: eight-tag legend synchronised across README/CITATION/companions;
  licenses stated (MIT code, CC-BY-4.0 docs); CITATION.cff preferred-citation.

Files: `LMU_V3_26_consolidated.tex`, `LMU_V3_26_consolidated.pdf` (22 figures,
unchanged set). Zenodo: new version DOI under concept DOI `10.5281/zenodo.20692157`.

---

## v3.25 — 2026-07-02

Consolidated deposit; the document-internal revision chain 3.18 → 3.25 lives in the
`.tex` revision history. Highlights (per the README version table): catalysis endpoint
sharpened and the two open premises homed to named field-wide problems (3.23);
negentropy/arrow homing and the one-flash-one-aeon convention (3.24); GW231123 and
five-array PTA rows added, looked-at not load-bearing (3.25).

Files: `LMU_V3_25_consolidated.tex`, `LMU_V3_25_consolidated.pdf` (22 figures — adds
`lmu_v321_loop_cascade.png` to the v3.17 set). Zenodo: new version DOI under concept
DOI `10.5281/zenodo.20692157`.

---

## v3.17 — 2026-06-24

Consolidated mathematical & empirical pass. Supersedes v3.13 for all physics content.
**No spine / axiom / falsifier change** across 3.13 → 3.17 — the additions are dead-end
logs, interpretive consolidation, and measured-fact citations (net epistemic direction
neutral-to-down).

- **Live-front fact pins:** DESI/SN "Dovekie" recalibration (Popovic et al. 2026);
  M87 polarimetry-vs-twisted-light spin split; MRG-M0138 (Newman et al. 2026);
  GW250114 area-theorem anchor; JWST over-massive black holes.
- **Dead-ends logged:** energy/event-based ignition (C4); GW-tidal-stretch-as-dark-energy
  (A2-GW); finite-L0 / closed-box-bounce fork (three converging walls — temperature
  obstruction, GSL/ρ_cross, no-hair).
- **Item (M) opened** — island/aggregation-site mass function — with extreme-value
  machinery cited (Harrison & Coles 2011; Behroozi & Silk 2018).
- **Cosmic-no-hair grounding** for the smoothness premise (Wald 1983; Friedrich 1986;
  Carroll & Chatwin-Davies 2018).

Files: `LMU_V3_17_consolidated.tex`, `LMU_V3_17_consolidated.pdf` (21 figures, unchanged
set). Zenodo: new version DOI under concept DOI `10.5281/zenodo.20692157`.

---

## v3.13 — 2026-06-14

First public deposit. Consolidated mathematical & empirical pass.

- GitHub repository created and cleaned (duplicate nested folder removed).
- Zenodo archival: concept DOI `10.5281/zenodo.20692157`, version DOI
  `10.5281/zenodo.20692158`.
- OSF preregistration of falsifiers F1–F4 at `osf.io/2ac8x` (CC BY 4.0).

Files: `LMU_V3_13_consolidated.tex` (+ companion, glossary, 21 figures).

> Date shown is the deposit session; if your Zenodo record lists a different
> publication date, use that.

---

*Author: Pitarn Rungsiyapornratana (ORCID 0009-0004-6411-2201).
Documents CC-BY-4.0; code MIT.*
