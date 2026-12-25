# ABOUT & TAGS — copy-paste pack (GitHub + Zenodo + OSF) — V3.35, 2026-12-25

Everything below is paste-ready. License decision (made): **CC-BY-4.0** for documents and figures (`LICENSE-docs`), **MIT** for code (`LICENSE`).

> **Note on the git flow (read first):** V3.35 goes to `main` by pull request on 2026-12-24; tag `v3.35` on `main` only after that merge. The last GitHub release is v3.32 (2026-12-17). V3.33 and V3.34 were working steps of the same day and are not released on their own; this pack covers 3.33 to 3.35. Check on Zenodo which version was deposited last; skipped ones can stay skipped, the concept DOI keeps resolving.

---

## 1) GitHub — "About" box (repo Settings → gear icon next to About)

**Description (≤350 chars):**

> Loop Mega Universe (LMU) — cyclic black-hole cosmology framework: cold balls left by dead zones join, fall in and flip into a new zone; its black holes evaporate and it comes to rest as the arena again. One round in 12 linked formulas, held against 33 measurements. Hypothesis, status-labelled, pre-registered falsifiers. V3.35, 156 pp.

**Website:** `https://doi.org/10.5281/zenodo.20692157`

**Topics (paste one by one; GitHub allows 20):**

```
cosmology
cyclic-cosmology
black-holes
dark-energy
quintessence
desi
hawking-radiation
page-curve
entropic-time
alpha-attractors
entropy
arrow-of-time
supermassive-black-holes
gravitational-waves
pulsar-timing-array
theoretical-physics
inflation
open-science
latex
physics
```

---

## 2) GitHub — release v3.35 (Releases → Draft new release)

**Tag:** พิมพ์ `v3.35` ในช่อง tag แล้วเลือก **Create new tag: v3.35 on publish** (target: `main`) · **Title:** `LMU V3.35 — the loop in formulas, held against 33 measured things`

**Release notes (paste):**

```
V3.35 (2026-12-24, last edited 2026-12-25) — 156 pp, XeLaTeX ×3, 0 errors.
code/verify_all.py --tex --full: ALL PASS. No falsifier threshold changed.
Covers V3.33, V3.34 and V3.35. Pages 1 to 13 are complete in themselves.

- One round as twelve links of formulas; what one link gives is what the next
  one takes, back to the first (code/lmu_chain.py). A book of all other formulas
  with owners and scripts.
- Cold balls left by dead zones join; past 9.4 g one cannot hold itself up, falls
  in, reaches the ceiling and flips onto a plateau (40 of 40 runs), which ends in
  a burst of heat. A dying hole passes the same point at 8.3 g: the last flash.
  Seen from U0: a tiny black hole and a flash, as much out as in.
- Held against 33 measured things: 25 fit. Not in agreement: the local expansion
  rate (7.5 sigma; 6.2 with a constant push, where two measurements contradict
  each other), lithium (every hot start), the tilt once DESI's distances are
  added (3.6), curvature (2.1).
- Joined is not proved. Chosen, not derived: the ceiling, a plateau field (T-model)
  with a kept charge, cold balls left over from the burst (nobody has computed how
  many, and as written the same quanta would have to vanish at the burst and last
  in the balls: the mechanism has to change), the still inside as the same U0, the push and its end, the first energy.
- How the pile forms (the author's picture): loose remains gather in U0 like scraps
  of paper on water until the pile is too dense to hold. For light grains that push
  one another a little, the leading candidate and not yet part of the chain, it takes
  1e22 to 1e37 years; balls that meet behave like black holes that merge; what a hole
  eats it gives back as light. Numbers under C4, all [Hypothesis] as a road.
- F4: the chain forecasts r = 0.0041 to 0.0043 inside its unchanged band.
- V3.33: the floor is exactly zero (author's decision). The tiny de Sitter ending,
  the finite entropy ceiling and F6's prediction are withdrawn; F6's falsifying
  line stays. "Dark energy" is a name here, not a finding.
- Withdrawn from V3.34, the editor's errors: "in equals out" forbids growth
  inside a zone; the food of our zone is the matter that we see.
- Dead-end log extended to E63. 67 more scripts in code/; 8 of the 106 that the
  document names were never kept.

Rollback: LMU_V3_32_consolidated.* and older files retained.
SSOT: review/LMU_SYNTHESIS_2026-07-07.md.
```

Attach to the release: `LMU_V3_35_consolidated.pdf` (and optionally the .tex).

---

## 3) Zenodo — new version under concept DOI 10.5281/zenodo.20692157

**Nothing to upload by hand.** Zenodo takes each GitHub release by itself and makes the new version, with a zip of the repository and the text of `CITATION.cff` (seen 2026-12-25 on the record of v3.32). A **New version** made by hand as well would put 3.35 there twice. Use the block below only to edit the text of the record that Zenodo has made (your record → **Edit**), or if none has appeared an hour after the release.

- **Resource type:** Publication → Preprint
- **Title:** `Loop Mega Universe (LMU): a cyclic black-hole cosmology framework — V3.35`
- **Authors:** Rungsiyapornratana, Pitarn — ORCID `0009-0004-6411-2201`
- **Version:** `3.35` · **Publication date:** `2026-12-25` · **Language:** English
- **License:** CC-BY-4.0
- **Related identifiers:**
  - `https://github.com/wow116sk-collab/Loop-Mega-Universe` — *is supplemented by*
  - `https://osf.io/2ac8x` — *is supplemented by*
  - `https://doi.org/10.17605/OSF.IO/CN3B4` — *is supplemented by* (pre-registered falsifiers)
- **Files:** `LMU_V3_35_consolidated.pdf`, `LMU_V3_35_consolidated.tex`

**Description (paste):**

```
Loop Mega Universe (LMU) is a worldview-level synthesis — explicitly a lens,
not a new predictive theory — wiring established, cited physics into one
cyclic black-hole cosmology. The arena U0 is endless, still and at zero, empty but
for what dead zones leave in it. Loose remains gather there like scraps of paper on water
(the author's picture). Among them small balls of something extremely cold, each in one
quantum state and with no edge (Kaup 1968; Ruffini & Bonazzola 1969), meet and join.
Past a critical mass of about 9 g such a ball falls in, is pressed to the ceiling of
loop quantum cosmology (Ashtekar, Pawlowski & Singh 2006) and flips onto a plateau,
where space widens (Starobinsky 1980; Guth 1981) until a burst of heat. From U0 this is
a tiny black hole and a flash, as much out as in. Inside runs a zone like ours:
elements, first light, and the black-hole ladder (L4 gas/stars → L3 galactic BH → L2 BCG
BH → L1 last survivor), until the push behind the expansion fades and the last holes
evaporate (Hawking 1974). What is left is endless, still and at zero: U0 again.

V3.35 joins this round in twelve links of formulas, each taking what the one before
gives, and holds it against 33 measured things; 25 fit. It does not agree with the local
expansion rate (where two measurements contradict each other), with lithium (as no hot
start does), nor, at 3.6 sigma, with the tilt of the first light once DESI's distances
are added. Joined is not proved: the loop as a whole is a hypothesis, and six assumptions
that it rests on are listed.

Every load-bearing claim carries one of nine status tags ([Fact], [Fact-theory],
[Hypothesis], [Speculation], [Design], [Open], [Dead-end], [Auditor], [Bridge]); every mechanism is
attributed to its owning literature; dead ends are retained in failure logs.
Pre-registered falsifier lines (immutable, OSF DOI 10.17605/OSF.IO/CN3B4): F1 dark energy
(canonical thawing, no phantom crossing; DESI-Y5 ~2027), F2 black-hole spin (BHEX era),
F4 tensor band (0.0018–0.009; the chain forecasts r = 0.0041–0.0043, against the current
r < 0.034; LiteBIRD-decisive), F5 the predicted ABSENCE of CCC-style Hawking points
(2023–24 reanalyses: consistent), F6 no future anti-de-Sitter turn (its prediction of a
tiny positive floor was withdrawn in V3.33, before the data; its falsifying line stays).

Since V3.33 the floor is exactly zero (author's decision), and "dark energy" is a name in
this file, not a finding. The older roads stay in the document as record and alternative:
the last survivor's flash on a plateau, now one road with the above, and Penrose's
conformal rescaling with its wiring.

Two research layers were added in V3.29. (1) Wiring closure rounds 1–4,
adversarially verified: the identification ω = the prior aeon's conformal factor = the
inflaton is not promotable to [Fact] by any local, dynamical, entropic, or
geometric principle tried — the residual freedom is a conformal-diffeomorphism
zero-mode (gauge) plus one legitimately-free York initial datum plus the
field-wide amplitude input; the plateau reading is naturalness-favoured and
measurement-decided. (2) The τ_aeon entropic-clock layer [Hypothesis,
wiring-only]: the aeon's internal time is identified with the accumulated
coarse-grained entropy flow of its own ledger — crawling on the tiny-de-Sitter
tail, diverging integrably into the terminal flash, stalling
through inflation, re-arming at reheating — with a closed pre-bang form and
the identity "undiluting ⟺ timeless" (w = −1) compressing the cold→hot
transition to a single statement. A twice-swept literature-ownership pass
(~90 papers) finds this combination unoccupied among cosmological models;
the operational laboratory precedent is Barontini (Phys. Rev. Research 8,
L022047, 2026), with cosmological single-history neighbours credited
(Weberszpil & Sotolongo-Costa 2026; Martyushev 2016; Hauret–Magain 2017;
Bojowald–Tavakol 2008). A 14-agent stress test (continuity / logic / units)
closed with all 36 findings fixed and verified.

Empirical inventory (live-verified July 2026) includes DESI DR2, the six-relic
compilation (Cohn et al. 2025) with ALMA dynamical masses, JWST over-massive
black holes (A2744-QSO1), GW231123 (LVK 2025), and the nanohertz
gravitational-wave background across five pulsar timing arrays including
MeerKAT MPTA (Miles et al. 2025). The Planck spine is kept as the reference;
post-Planck results are carried as tagged drift records.

Keywords: cyclic cosmology, black-hole cosmology, dark energy, quintessence,
DESI, Hawking evaporation, Page curve, entropic time, relational time,
α-attractors, entropy, negentropy, arrow of time, aeon, supermassive black
holes, relic galaxies, GW231123, pulsar timing array, de Sitter stability,
measure problem, Loop Mega Universe, LMU.
```

**Keywords field (semicolon list):**
`cyclic cosmology; black hole cosmology; dark energy; quintessence; DESI; Hawking evaporation; Page curve; entropic time; relational time; alpha-attractors; entropy; negentropy; arrow of time; aeon; supermassive black holes; relic galaxies; red nuggets; M-sigma; GW231123; pulsar timing array; NANOGrav; inflation; measure problem; de Sitter stability; conformal cyclic cosmology; Loop Mega Universe; LMU`

---

## 4) OSF — deposit under the existing project (osf.io/2ac8x)

(OSF → your project → **Files** → upload; then set the wiki/description + a component tag. Keep the exact phrase "Loop Mega Universe (LMU)" in the title so the search index links it to GitHub/Zenodo. The falsifier pre-registration CN3B4 is immutable and unchanged — F1–F6 thresholds did not change up to 3.35, so NO new registration is needed. 3.33 withdraws the *prediction* of F6, a tiny positive floor; its falsifying line stays, and the change is logged in the document before the data.)

- **Title:** `Loop Mega Universe (LMU): a cyclic black-hole cosmology framework — V3.35`
- **Files to upload:** `LMU_V3_35_consolidated.pdf` (and `.tex`); optionally `README.md`, `OPEN_PROBLEMS.md`, `STORY.md`.
- **Description / wiki (paste):** use the Zenodo description block above (§3).
- **License:** CC-BY-4.0 (Add-ons/Settings → License).
- **Related links (project → Settings or the wiki):**
  - GitHub: `https://github.com/wow116sk-collab/Loop-Mega-Universe`
  - Zenodo (concept DOI): `https://doi.org/10.5281/zenodo.20692157`
  - Pre-registration: `https://doi.org/10.17605/OSF.IO/CN3B4`
- **Tags (OSF supports free tags):** `cosmology`, `cyclic cosmology`, `black holes`, `dark energy`, `DESI`, `entropic time`, `Loop Mega Universe`, `LMU`.
- Keep the previous version's file too (OSF keeps a revision history per file if you upload with the same name; or add `_V3_35` in the filename, as done here).

---

## 5) กันลืม — ชุดคำค้นหาตัวเอง (self-search cheat sheet)

พิมพ์อันไหนก็เจอ (หลัง index แล้ว ~ไม่กี่วันสำหรับ GitHub, Zenodo เร็วกว่า):

- `"Loop Mega Universe" cosmology`
- `"Loop Mega Universe" Rungsiyapornratana`
- `LMU "one flash, one ignition, one aeon"`  ← วลีลายเซ็น (รูปเก่า "One flash = one bubble = one aeon" ยังอยู่ในชั้นเอกสารเก่า — ค้นทั้งสองรูป; ตั้งแต่ V3.31 เขียนว่า "one flash that catches = one ignition = one aeon")
- `zenodo 20692157`
- `site:github.com Loop-Mega-Universe`
- `wow116sk-collab`
- ภาษาไทย: `จักรวาลวิทยา "Loop Mega Universe"` (มีบทคัดย่อไทยใน README ให้ google เก็บ)

เคล็ดให้ติด index แรง: ใช้วลี **"Loop Mega Universe (LMU)"** เป๊ะๆ ทั้งใน (1) บรรทัดแรก README, (2) GitHub About, (3) Zenodo title, (4) OSF title — ทำแล้วในไฟล์ชุดนี้ทั้งสี่จุด

---

## 6) ลำดับอัพโหลด (กันงง)

1. Merge branch → main: V3.35 **ต้องอยู่บน `main` ก่อนทำข้อ 3** (tag `v3.35` จะถูกสร้างอัตโนมัติตอนกด Publish release ในข้อ 3)
2. GitHub: Settings → About → วาง Description + Website + Topics (ข้อ 1 — ข้อความใหม่ของ V3.35)
3. GitHub: Releases → Draft new release → ช่อง tag พิมพ์ `v3.35` → **Create new tag on publish** (target `main`) + Title/notes (ข้อ 2) + แนบ `LMU_V3_35_consolidated.pdf` → Publish
4. Zenodo: **ไม่ต้องอัพเอง** พอ Publish release แล้ว Zenodo เก็บเวอร์ชันใหม่ให้เองใต้ record เดิม (ข้อความมาจาก `CITATION.cff`) → เปิดดูว่า v3.35 ขึ้นแล้วและจด DOI ย่อย · อย่ากด New version ซ้ำ จะได้สองเวอร์ชัน
5. OSF: อัพ PDF (ข้อ 4) + ลิงก์ GitHub/Zenodo — **ไม่ต้องลงทะเบียน falsifier ใหม่** (เกณฑ์ไม่เปลี่ยน CN3B4 เดิม govern ต่อ)
