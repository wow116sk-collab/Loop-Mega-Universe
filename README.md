# Loop Mega Universe (LMU) — a cyclic black-hole cosmology framework

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20692157.svg)](https://doi.org/10.5281/zenodo.20692157)

**Current version: V3.38 (2026-12-27) — 177 pp, XeLaTeX.**
Author: Pitarn Rungsiyapornratana ([ORCID 0009-0004-6411-2201](https://orcid.org/0009-0004-6411-2201)) · [Zenodo (all versions)](https://doi.org/10.5281/zenodo.20692157) · [OSF](https://osf.io/2ac8x) · [OSF pre-registration — falsifiers](https://doi.org/10.17605/OSF.IO/CN3B4)

**New here?** Pages 1 to 20 of [`LMU_V3_38_consolidated.pdf`](LMU_V3_38_consolidated.pdf) are complete in themselves: the whole round, its formulas, and a table against 38 measured things, and what each way of measuring takes for granted. Where each kind of galaxy sits on the black-hole ladder is on pages 32 to 37. [STORY.md](STORY.md) is the plain-language telling of the older V3.28 picture; the start of a zone, the arena and the ending have changed since.

## What this is

LMU is a **worldview-level synthesis, not a new predictive theory**: it wires *established, cited* physics into one coherent cyclic picture and then subjects the wiring to falsifiers. Every mechanism belongs to its published owner (attribution rule R7 is enforced throughout the document); the framework's own contributions are the conventions, the read-acrosses, and the wiring.

**The cycle in one paragraph (V3.38).** The arena U0 is endless, still and at a floor of exactly zero, empty but for what dead zones leave in it `[Design]`. Loose remains gather there, slowly and with no deadline, like scraps of paper on water, until the pile is too dense to hold (the author's picture; clumps that tighten by themselves: Lynden-Bell & Wood 1968) `[Hypothesis]`. Most of them are light grains of dark matter that push one another a little. The middle of such a clump becomes one ball in a single state, with no edge (boson stars: Kaup 1968; Ruffini & Bonazzola 1969; with a push of their own: Colpi, Shapiro & Wasserman 1986), and it goes on growing until, at about thirteen Earths, it cannot hold itself up. It falls in all at once. On the way down the grains are pressed together into the heavy quanta of another field (light grains pressed into heavy ones: after Kaplan & Nelson 1986; Alexander & Biswas 2009), the fall is stopped at the ceiling and flips (loop quantum cosmology: Ashtekar, Pawlowski & Singh 2006). That throws the heavy field onto a high plateau, where space widens and is made even (Starobinsky 1980; Guth 1981; Kallosh & Linde 2013), and the plateau ends in a burst of heat that leaves new light grains behind. From U0 all this is a black hole 24 cm across, which gives back all that it took over ~10⁵⁴ years and ends in a flash (Hawking 1974; Arnowitt, Deser & Misner 1962; Blau, Guendelman & Guth 1987). Inside runs a zone like ours: elements, first light, stars, and the black-hole ladder (author's rule): L4 has no hole, L3 has one and has not eaten, L2 has eaten, L1 is left alone and nobody pulls it any more. In the end the zone's push (usually called dark energy; here only a name) fades. What has come off and is held by nobody goes back into U0 as grains or energy; a black hole is still part of the zone until it has evaporated. What is left is endless, still and at zero: it has become U0, and the grains in it gather again. The order of the steps is the author's; the physics in each belongs to the owners named. The loop as a whole is `[Hypothesis]`.

**What changed since V3.37.** The chain of twelve links stays as it is. Every measured number was held against the latest results (27 December 2026), with several sources where one is not confirmed. The table against measurement has 38 rows now: 27 fit, 3 press, 3 conflict (the local expansion rate, lithium, the lopsided counts of far galaxies), and the rest are open or put in. A new table says what each way of measuring takes for granted and whether LMU grants it. The corrected supernova sets of 2026 put the push field at ~2.9 to 3.4σ from the data; a direct fit with them is owed. Part I has the author's picture of why the end of a tail comes off in clumps, a tail of magnetic powder (`code/data_refresh_v338_check.py`, `code/magnet_powder_check.py`, `code/push_is_the_brake_check.py`).

**What changed in V3.37.** The chain of twelve links stays as it is. *The ladder in words is back* (Part I, §1): the pages of V3.4 on which kind of galaxy sits on which rung had been lost since V3.5, and the author ruled on every open point the same day. The rule was then held against every line of the document and against 32 kinds of galaxy: 29 find one rung, none finds two, 3 cannot be placed because their hole or their meals are not known (`code/ladder_against_the_sky_check.py`). "Most galaxies sit on L2" holds for grown galaxies (78 to 97%, a share that rests on simulations) and not for all heads, since the tiny ones are mostly L4. *What gets into U0* is grains or energy that nothing holds any more, and no black hole before it has dissolved; an older reading, "the gate is the push, not the mass", was the editor's and is withdrawn (`code/hole_is_still_u1_check.py`, `code/come_off_or_held_check.py`).

**What changed from V3.35 to V3.36.** In V3.35 the pile was a ball of ~9.4 g made of the plateau field itself. That broke inside itself: the same quanta had to vanish at the burst and to last in the balls. Now two things share the work, a light grain that lasts and a heavy field that vanishes and is made anew under pressure. Gaps that others have already worked on are filled from print, with their names (front part, section E), and a sky with no push at all was held against the data and fails (`code/no_push_fit.py`). The older roads stay in the document: V3.35 as deposited, the last survivor's flash, and Penrose's conformal rescaling.

**Two axioms** in the older parts: the substrate (q) and Λ (a constant; no origin mechanism sought). What the chain assumes is listed in the front part, D; there dark matter is the light grain ψ. Dark matter is *not* a given — it is re-created each aeon at the hot boundary as a collisionless thermal relic, symmetric with baryons.

## Methodology (labels or it didn't happen)

Every load-bearing statement in the document carries a label:

- **[Fact]** — measured / peer-reviewed,
- **[Fact-theory]** — established theory,
- **[Hypothesis]** — an assumption with literature support (the framework's own machinery included),
- **[Speculation]** — no equations yet,
- **[Design]** — structural choice,
- **[Open]** — unsolved,
- **[Dead-end]** — failed (kept as failure logs),
- **[Auditor]** — editor addition,
- **[Bridge]** — a join between two pieces of physics that is LMU's own: a hypothesis the round cannot do without. It names what would break it (table of five in Part 0).

*(Working alias in session logs: Fact-eq ≡ Fact-theory with the checkable numbers shown.)*

**Not proved is not refuted.** An idea is closed only by a measurement, by a number worked out from measurements, or because it breaks inside itself; if only a model speaks against it, it is a tie. It gains no weight by not being refuted, either.

Dead ends are kept, not deleted (failure logs); rebuttals are tested for wrong-population sampling (R8); "verdict right, numbers wrong" is treated as the worst failure mode (R6).

## Verification culture

Independent recomputation, not self-citation: the physics-constant spine is re-derived from CODATA (Hawking temperature, evaporation time, Bekenstein–Hawking and Zurek 4/3 entropies, Nariai ceiling); the dark-energy sector is re-integrated from the Klein–Gordon equation (6/6 (w₀, wₐ) rows reproduced to three decimals, no phantom crossing — Vikman); dimensional audits pass 13/13; the relic-galaxy statistics reproduce exactly from the published dynamical masses. Verification scripts live in `/code` (the index at the end of the document lists the 113 that its text names; 8 from June 2026 were never kept). Start with `lmu_chain_psi.py` and `lmu_chain.py`, which run the whole round and print it against measurement; `cold_ball_and_flip.py` and `push_fit.py` (needs the public tables of [CobayaSampler](https://github.com/CobayaSampler)) are its two longer integrations. The backbone: `verify_all.py` (CODATA spine, Klein–Gordon m-scan, relic statistics, N_Q budget, tex integrity) and `lmu_endgame_repro.py` (Result-2 endgame run provenance).

## Pre-registered falsifier lines

- **F1 — dark energy:** a canonical thawing field can match DESI DR2's w₀ *or* wₐ, not both (document shows the full m-scan); **DESI-Y5 (~2027)** sharpens or breaks this.
- **F2 — black-hole spin:** survivor/BCG spin history; next-generation EHT / **BHEX era (2030s)**. Current inventory already logs M87* polarimetry (Wong et al. 2025) disfavouring high spin as an *offsetting* flag.
- **F3 —** re-scoped: the P(k) re-initialization falsifier was ruled and re-scoped at V3.12 (see in-document revision history).
- **F4 — single-instanton origin signature** ("Open, flat, smooth by one instanton — and a clean F4"): registered as r ≈ 0.0037 (the α=1 spine) within the plateau band **0.0018–0.009** on the (n_s, r) locus — 0.009 is the α=2.44 upper edge of the 10¹⁶ GeV ignition scale — against the current bound r < 0.034 (95% CL, 2025 combined Planck+SPT-3G+ACT+BICEP/Keck); **the larger Simons Observatory** (error 0.0012 by 2035, forecast) would see the chain's value at ~3.4σ and **LiteBIRD** (0.002 in all, new plan) at ~2σ; CMB-S4 was ended in July 2025. The band does not move; inside it the chain (V3.36, unchanged since) forecasts **r = 0.0039–0.0043** with n_s = 0.9618–0.9634, and it breaks above 0.006 or below 0.003.

These lines (plus **F5** — the predicted *absence* of CCC-style Hawking points / concentric circles — and **F6** — registered as a tiny-positive-de-Sitter endgame, falsified by a future AdS transition; since V3.33 LMU takes the floor as exactly zero, so F6 keeps its falsifying line and loses its prediction, a model change logged before the data) are **pre-registered on OSF** with fixed, immutable thresholds, before the deciding data: **[doi.org/10.17605/OSF.IO/CN3B4](https://doi.org/10.17605/OSF.IO/CN3B4)** (see `FALSIFIERS_preregistration_V3.28.pdf`).

## What is open (owned, not hidden)

The twelve links join, each taking what the one before gives (`code/lmu_chain_psi.py`, `code/lmu_chain.py`). **Joined is not proved.** The chain closes only with these, and none of them is confirmed by a measurement:

- **Dark matter is such a grain** `[Hypothesis]`: a boson of 5.03 GeV that pushes its own kind. Owed: why it is so light beside the heavy field, and what keeps its count for 2×10²⁸ years. Candidates for both are in print (front part, section E).
- **What the burst leaves** `[Open]`: one grain in 10⁸ has to be left when the rest vanish in pairs, and the light of those has to go somewhere that does not show.
- **The ceiling and the flip** `[Hypothesis]`, from loop quantum cosmology, which no measurement has tested. Needed: a ceiling more than ~90 times above the density of the plateau.
- **A plateau field that light grains can make** `[Hypothesis]`: the T-model of the α-attractors at α = 1, V = V₀ tanh²(|Φ|/√6 M_P) (Kallosh & Linde 2013).
- **That the hole lasts** `[Hypothesis]`: the loop needs the long life, ~10⁵⁴ years. One disputed reading of the theory behind the ceiling opens a hole of dust after ~10¹⁷ years; if a hole with a zone in it did that, the loop would break (`code/hole_life_conditions_check.py`).
- **That the inside, once still, is the same U0** `[Hypothesis]`: it has every mark of U0, but it cannot be checked from here.
- **The push, and that it ends** `[Hypothesis]`: it belongs to the zone, not to U0. **The first energy in U0** `[Hypothesis]`, a starting assumption.

**Against measurement.** Of 34 measured things 26 fit. Most of these come out the same in the standard account of the sky, so they are no support for LMU by themselves. Not in agreement:

- the local expansion rate, 73.50 ± 0.81 km/s/Mpc, against 66.9 with the pinned field (7.5σ) and 68.2 with a constant push (6.2σ). Two measurements contradict each other here, so no model of the push can meet both;
- lithium, as for every hot start;
- the tilt of the first light, 1.9σ off, and 3.6σ once DESI's distances are added (1.5 and 3.2σ with the hottest burst that the chain allows). That second step comes from taking dark matter to weigh the same at all times and closes if field A sets its mass `[Hypothesis]` (Part VII, "The tilt taken apart"; `code/tilt_from_974_to_962_check.py`); curvature, 2.1σ.

**The older roads, kept in the document:** the *wiring* (ω, the prior aeon's conformal factor, is the inflaton) `[Hypo → soft/favoured]`, which the chain does not use, and the *chance per flash* `[Hypothesis, no value]`. In the chain a round pile that falls in starts a zone in every run of the main road; what is unknown is how large and dense the clumps are that reach U0.

**Field-wide, not LMU-private:** de Sitter stability, the swampland, the measure problem, the value of the vacuum energy. That a floor of *exactly* zero is chosen and not derived is LMU's own debt again since V3.33. Single source of truth for open-item status: `review/LMU_SYNTHESIS_2026-07-07.md`.

**The full research map — every open problem with its status, the expertise it needs, and where to look:** [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md).

## Empirical anchors in the current inventory (live-verified July 2026)

DESI DR2 (arXiv:2503.14738) · six-relic compilation Cohn et al. 2025 (arXiv:2504.00172) + Walsh 2015–17, Cohn 2021–24 ALMA masses · NGC 384 · JWST over-massive BHs incl. A2744-QSO1 (Juodžbalis et al. 2026) · UHZ1 (contested) · **GW231123** (LVK 2025: 137+103 → 225 M☉, χ ~ 0.9/0.8 — mass-gap, merger-built; caveats logged) · nanohertz GW background, five concordant PTAs incl. MPTA (Miles et al. 2025) · Planck 2018 · BICEP/Keck.

## Recent versions

| Version | Date | One-liner |
|---|---|---|
| 3.38 | 2026-12-27 | **Measured numbers brought up to date, and the powder tail.** 38 rows against measurement (4 new: counts of far galaxies, clumping of matter, one odd knock in LZ, a claimed glow of dark matter); several sources for helium, old stars, the expansion rate, knocks between dark grains and the hole of NGC 1277; a table of what each way of measuring takes for granted; notes on the corrected supernova sets, the dispute about w < −1, and who will measure r. The author's powder tail beside the stalk of grass. 3 new scripts. No equation, chain number, axiom or threshold changed. V3.37 kept as the rollback point |
| 3.37 | 2026-12-26 | **The ladder in words, and every kind of galaxy on it.** The pages lost in V3.5 are back in Part I, in the form of the author's rulings of 26 December: no hole, L4; a hole and no meal yet, or being eaten, L3; has eaten, L2 (our galaxy too); left alone, L1, of any size and number. His picture of the way to L1: a stalk of grass in full flower, carried at a run. Held against 32 kinds of galaxy and a head count. **What gets into U0:** grains or energy that nothing holds; a hole is still part of its zone until it has dissolved (dead end E40 taken back for holes). Corrected: Sgr A* L3 → L2; NGC 1277 is not isolated; A2261 and TON 618 no longer count as L2. 7 new scripts. No equation, chain number, axiom or threshold changed. V3.36 kept as the rollback point |
| 3.36 | 2026-12-25 | **The light grain all along the chain** (author's decision: ψ is a boson). The pile that falls in is now ~13 Earths of light dark grains and not a 9.4 g ball of the plateau field; its hole is 24 cm across and lasts ~10⁵⁴ years; C3 to C8 written anew, one script for the round (`code/lmu_chain_psi.py`). New: section E, ten gaps filled from the work of others, with names; no push at all (timescape) held against DESI DR2, supernovae and the first light, and it fails (E65); field A is zero in U0 and every zone has its own, with what can lift it; what the loop asks of the life of the hole. Two outside reviews taken in. Forecast r = 0.0039 to 0.0043; no threshold moved. V3.35 kept as the rollback point |
| 3.35 | 2026-12-24 | **The loop in formulas:** twelve links, each taking what the one before gives; a book of all other formulas with owners and scripts; a table against 33 measured things. The critical point gets a number (9.4 g for a cold ball, 8.3 g for a dying hole) from the strength of the ripples in the first light; 40 of 40 flip runs reach the plateau; the push fitted directly to DESI DR2, the first light and four supernova sets. The editor's errors of 3.34 withdrawn (E59–E62). F4 tests the author's road again; no threshold moved. V3.32 kept as the rollback point |
| 3.34 | 2026-12-24 | Working step, not deposited on its own: a front part that stands alone; the pile that flips; zones of every age; disorder makes the time of U0 run; blind spots against the latest data; dead-ends E49–E58; index of scripts. Its reading that "in equals out" forbids growth inside a zone was wrong and is withdrawn in 3.35 |
| 3.33 | 2026-12-24 | Working step, not deposited on its own: audit of 3.32. **Floor exactly zero** (author's decision); "dark energy" is a name here and not a finding; the finite entropy ceiling and F6's prediction withdrawn; the in-plane kick added to the recoil formula; rings that cross in U0; supplement on how the holes move and on the edge of sight; dead-ends E21–E48 |
| 3.32 | 2026-12-17 | **U0 does not expand** (author's decision): a still, rippled arena, with the dust background and the tiny de Sitter ending said of the zones only; a beginning that cannot be found replaces "no global beginning"; everything returns in full and never more; new zones draw on a shared pile; pressure and the quantum flip as the candidate for what makes a pile catch, with its limits; a table of **real objects on every rung** (new: heavy seeds in a simulation, CW-LRD-z10, the pair MG B2016+112); "network, not a staircase" restored; **citation corrected** (Massonneau 2023 was on the wrong side); **dead-end log extended** (E1–E20). Additions only; no equation, number, axiom or falsifier threshold changed. V3.31 kept as a rollback point |
| 3.31 | 2026-12-17 | Text sync after the author's decision that **the last flash may fail to catch**: the relighting goes from certain to [Hypothesis] with an owed chance per flash; Open joint 2 marked as superseded (V_min = 0 is not LMU's position since 3.27); the inflaton potential named as the α-attractor **E-model**; no equation, number, axiom or falsifier changed. V3.30 kept as a rollback point |
| 3.30 | 2026-11-01 | Naming fix only: the arena label **L0 → U0** throughout (178 places) so it is not read as another rung of the L4→L1 black-hole ladder; no equation, number, axiom or falsifier changed; three figures still show "L0" and await regeneration |
| 3.29 | 2026-07-11 | Release consolidation of the post-3.28 run: **wiring closure rounds 1–4** (not promotable by principle — the residual is a conformal-gauge zero-mode + one free York datum + the field-wide amplitude; hot-flash lock-out + anomaly isotropy penalty keep the plateau *favoured*; decided by measurement, F4/F5); **NEW τ_aeon entropic-clock layer** [Hypo, wiring-only] — the aeon's internal time = its own coarse-grained entropy flow (energy = sawtooth, time = staircase; pre-bang closed form, finite in τ; w=−1 ⟺ undiluting ⟺ timeless compresses cold→hot to one line; explains why F4/F5 are the only two observational windows; ownership swept twice — unoccupied among cosmological models, Barontini PRR 2026 = lab precedent); observational snapshot folded (r < 0.034 tightening toward the F4 band; Hawking-point 2023–24 nulls consistent with F5); relic-discrimination criteria pinned (a confirmed *structured* crossing would falsify LMU, not confirm it); OPEN_PROBLEMS.md research map + ledger sync. V3.28 kept as a rollback point |
| 3.28 | 2026-07-08 | Release consolidation of the post-3.27 run: CEAW reinstated (L2 state-diagnostic); external-cosmology refresh (ACT DR6 n_s↑, ν-anomaly, CCBH, DESI DR2) folded in as drift; ACT-tension resolved via extended α-attractor (borrowed, one tuned parameter); wiring bridge tightened + selection argument → ω=inflaton now [Hypo→soft/favoured]; the "+3 spread" **re-derived to the standard flatness problem** (verified), its residue relocated into the wiring's flash→plateau IC family → LMU-specific gaps collapse to one linked question. V3.27 kept as a rollback point |
| 3.27 | 2026-07-07 | Deterministic-flash reset (supersedes the Volovik/P>0 collapse); tiny de Sitter endgame → finite 10¹²² ceiling; LMU-specific open items reduced to two (the "+3" spread [soft], the ω=inflaton wiring [Hypo]); de Sitter stability / swampland / P>0 reframed as field-wide, not LMU closure-blockers. Split into its own file; V3.26 kept as a rollback point |
| 3.26 | 2026-07-04 | External-review + adjudication pass (PR #1, rulings R1–R29): PDF link plumbing repaired (104→103 pp), ε_DESI 4.6×10⁻² adopted body-wide, M87* spin [Open — contested], verification suite in /code |
| 3.25 | 2026-07-02 | + GW231123 and five-array PTA rows (looked-at, not load-bearing) |
| 3.24 | 2026-07-02 | Negentropy/arrow homing (Frautschi gap, Eddington arrow, timeless Coleman bridge, Page-returned scramble); one-flash-one-aeon convention; Boddy–Carroll–Pollack citation repair |
| 3.23 | 2026-07-01 | Catalysis endpoint sharpened; the two open premises homed to the measure problem (Olum) and the Tolman conundrum (Steinhardt–Turok / Ijjas–Steinhardt / Pavlović–Sossich); Problem A sharpened to Volovik-P>0 vs Carroll-P=0 |

Full chain 3.4 → 3.38 lives inside the document's revision history.

## Repository layout

```
LMU_V3_38_consolidated.tex    LaTeX source (current)
LMU_V3_38_consolidated.pdf    compiled PDF (current)
LMU_V3_37_consolidated.*      previous public version — rollback point (3.28 to 3.32, 3.35 and 3.36 are kept too)
LMU_V3_27_consolidated.tex    LaTeX source (older rollback)
LMU_V3_27_consolidated.pdf    compiled PDF (older rollback)
LMU_V3_26_consolidated.tex    LaTeX source (older rollback)
LMU_V3_26_consolidated.pdf    compiled PDF (older rollback)
figs/                         the PNG figures, 22 of them in use (read via \graphicspath{{figs/}})
code/                         verification / run-provenance scripts
LMU_Companion_draft_v0.1.md   plain-language companion (draft)
LMU_companion_glossary.md     plain-language glossary
CONNECTION_MAP.md             cross-document connection map
ABOUT_AND_TAGS.md             copy-paste release pack (GitHub/Zenodo metadata)
CHANGELOG.md                  public-deposit milestones
Robotic_Mining_Architecture_Notes.md   standalone notes (not part of the LMU cosmology)
```

## Building

XeLaTeX, **three times** (TOC, references and long tables settle on pass 3). XeLaTeX is the recommended engine (`fontspec` + Latin Modern OpenType fonts); the preamble also carries a pdfTeX fallback branch that loads `lmodern`. Keep the figure PNGs in `figs/` next to the `.tex` (`\graphicspath{{figs/}}` is set in the preamble).

```
xelatex LMU_V3_38_consolidated.tex
xelatex LMU_V3_38_consolidated.tex
xelatex LMU_V3_38_consolidated.tex
```

Expected: 0 errors, 177 pages, 26 equation environments (33 numbered display equations including align rows); the formulas of the front part are not numbered.

## Cite

See `CITATION.cff` (GitHub's "Cite this repository" button), or cite the concept DOI, which always resolves to the latest version:

> Rungsiyapornratana, P. (2026). *Loop Mega Universe (LMU): a cyclic black-hole cosmology framework* (V3.38). Zenodo. https://doi.org/10.5281/zenodo.20692157

## บทคัดย่อ (ไทย)

**Loop Mega Universe (LMU)** คือกรอบสังเคราะห์จักรวาลวิทยาเชิงวัฏจักรบนฟิสิกส์หลุมดำ (V3.38): U0 คือที่ว่างไม่สิ้นสุด นิ่ง พื้นเป็นศูนย์ มีซากของโซนเก่าลอยอยู่ ค่อยๆ มากองรวมกันแบบหลวมๆ เหมือนเศษกระดาษบนผิวน้ำ จนแน่นเกินจะพยุงไหว ซากส่วนใหญ่คือเม็ดมืดเบาที่ดันกันเองนิดๆ ตรงกลางกองกลายเป็นก้อนเดียวไม่มีขอบ โตไปจนหนักราว 13 เท่าของโลกก็พยุงตัวเองไม่ไหว ยุบทีเดียว ระหว่างยุบเม็ดเบาถูกอัดรวมเป็นเม็ดหนัก ไปถึงเพดานแล้วพลิก ข้างในยืดออกจนเรียบแล้วระเบิดเป็นความร้อน กลายเป็นโซนใหม่แบบที่เราอยู่และทิ้งเม็ดเบาไว้ให้รอบหน้า ส่วนจาก U0 จะเห็นเป็นหลุมดำกว้าง 24 ซม. ที่ค่อยๆ คายของคืนหมดในราว 10⁵⁴ ปี แล้วจบด้วยแฟลช เข้าเท่าไรออกเท่านั้น ในโซนมีบันไดหลุมดำ คือไม่มีหลุม (L4) มีหลุมแต่ยังไม่เคยกิน (L3) เคยกินแล้ว (L2) และลอยโดดเดี่ยวไม่มีใครดึง (L1) พอแรงผลักหมด ของที่หลุดออกมาแล้วกลับเข้า U0 เป็นเม็ดหรือพลังงาน ส่วนหลุมดำต้องสลายก่อน ที่เหลือนิ่งและเป็นศูนย์ ก็คือ U0 อีกครั้ง ทั้งวงต่อกันด้วยสูตร 12 ข้อและเทียบกับสิ่งที่วัดได้ 34 รายการ การที่ต่อกันได้ไม่ได้แปลว่าพิสูจน์แล้ว กรอบนี้ประกาศตัวเป็น "เลนส์มอง" ไม่ใช่ทฤษฎีทำนายใหม่ ทุกกลไกอ้างเจ้าของในวรรณกรรม มีป้ายกำกับสถานะ 9 แบบ ([Fact]/[Fact-theory]/[Hypothesis]/[Speculation]/[Design]/[Open]/[Dead-end]/[Auditor]/[Bridge]) ทุกข้อกล่าวอ้าง และมีจุดทดสอบที่ลงทะเบียนไว้ล่วงหน้า (DESI-Y5, BHEX, LiteBIRD)

## License

Documents and figures: **CC-BY-4.0** (see `LICENSE-docs`). Code: **MIT** (see `LICENSE`).
