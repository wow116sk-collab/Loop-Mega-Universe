# ABOUT & TAGS — copy-paste pack (GitHub + Zenodo + OSF) — V3.38, 2026-12-27

Everything below is paste-ready. License decision (made): **CC-BY-4.0** for documents and figures (`LICENSE-docs`), **MIT** for code (`LICENSE`).

> **Note on the git flow (read first):** V3.38 goes to `main` by pull request on 2026-12-27; tag `v3.38` on `main` only after that merge. The last GitHub release before it is v3.36 (2026-12-25), on Zenodo as 10.5281/zenodo.25633302. V3.37 (2026-12-26) went to `main` and got no release of its own, so the notes of v3.38 cover both.

---

## 1) GitHub — "About" box (repo Settings → gear icon next to About)

**Description (≤350 chars):**

> Loop Mega Universe (LMU) — cyclic black-hole cosmology framework: light dark grains left by dead zones gather, fall in and flip into a new zone; its black holes evaporate and it comes to rest as the arena again. 12 linked formulas, held against 38 measurements. Hypothesis, status-labelled, pre-registered falsifiers. V3.38, 177 pp.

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

## 2) GitHub — release v3.38 (Releases → Draft new release)

**Tag:** พิมพ์ `v3.38` ในช่อง tag แล้วเลือก **Create new tag: v3.38 on publish** (target: `main`) · **Title:** `LMU V3.38 — held against the latest measurements, and the ladder in words`

**Release notes (paste):**

```
V3.38 (2026-12-27) — 177 pp, XeLaTeX ×3, 0 errors.
code/verify_all.py --tex --full: ALL PASS.
No equation, chain number, axiom or falsifier threshold changed.
Pages 1 to 20 are complete in themselves; the ladder is on pages 32 to 37.
V3.37 had no release of its own, so these notes cover it as well.

New in V3.38: every measured number held against the latest results
- The table against measurement has 38 rows: 27 fit, 3 press, 3 conflict,
  2 are open, 2 were put in, 1 is two measurements that press on each other.
  Most of those that fit, the standard account fits just as well.
- Conflicts: the local expansion rate, lithium, and the lopsided counts of far
  galaxies (new row, 5.4 sigma, disputed). The standard account has all three.
- Several sources where one alone is not confirmed: helium, the oldest stars, the
  expansion rate, knocks between dark grains, the hole of NGC 1277.
- New table: what each way of measuring takes for granted, and whether this
  document grants it.
- The supernova sets corrected in 2026 put field A at ~2.9 to 3.4 sigma from the
  data, by a short sum. A direct fit with them is owed.
- CMB-S4 has ended, so F4 will be decided in the middle of the 2030s. Its band
  does not move.
- The powder tail (author's picture): the powder at the end of a tail pulls on
  itself, holds together, and is off. The brake is the push, field A (hypothesis).

New since v3.36, from V3.37: the ladder in words
- L4 no hole; L3 has its hole and has not eaten, or is being eaten; L2 has eaten
  (our galaxy too); L1 left alone, pulled by nobody, any size, any number.
- Held against 32 kinds of galaxy: 29 find one rung, none finds two, 3 cannot be
  placed yet.
- What gets into U0 (author): grains or energy that nothing holds any more. A
  black hole is still part of its zone until it has dissolved.
- Corrected: Sgr A* from L3 to L2; NGC 1277 is not isolated; A2261 and TON 618
  no longer count as L2.

The chain of twelve links stays as in v3.36, with its forecast r = 0.0039 to 0.0043.
Joined is not proved: the loop as a whole is a hypothesis.

10 more scripts in code/ since v3.36.
Rollback: LMU_V3_37_consolidated.* and older files retained.
SSOT: review/LMU_SYNTHESIS_2026-07-07.md.
```

Attach to the release: `LMU_V3_38_consolidated.pdf` (and optionally the .tex).

---

## 3) Zenodo — new version under concept DOI 10.5281/zenodo.20692157

**Nothing to upload by hand.** Zenodo takes each GitHub release by itself and makes the new version, with a zip of the repository and the text of `CITATION.cff` (seen 2026-12-25 on the record of v3.35). A **New version** made by hand as well would put 3.38 there twice. Use the block below only to edit the text of the record that Zenodo has made (your record → **Edit**), or if none has appeared an hour after the release.

- **Resource type:** Publication → Preprint
- **Title:** `Loop Mega Universe (LMU): a cyclic black-hole cosmology framework — V3.38`
- **Authors:** Rungsiyapornratana, Pitarn — ORCID `0009-0004-6411-2201`
- **Version:** `3.38` · **Publication date:** `2026-12-27` · **Language:** English
- **License:** CC-BY-4.0
- **Related identifiers:**
  - `https://github.com/wow116sk-collab/Loop-Mega-Universe` — *is supplemented by*
  - `https://osf.io/2ac8x` — *is supplemented by*
  - `https://doi.org/10.17605/OSF.IO/CN3B4` — *is supplemented by* (pre-registered falsifiers)
- **Files:** `LMU_V3_38_consolidated.pdf`, `LMU_V3_38_consolidated.tex`

**Description (paste):**

```
Loop Mega Universe (LMU) is a worldview-level synthesis — explicitly a lens,
not a new predictive theory — wiring established, cited physics into one
cyclic black-hole cosmology. The arena U0 is endless, still and at zero, empty but
for what dead zones leave in it. Loose remains gather there like scraps of paper on water
(the author's picture). Most of them are light grains of dark matter that push one another
a little. The middle of such a clump becomes one ball in one quantum state and with no
edge (Kaup 1968; Ruffini & Bonazzola 1969; Colpi, Shapiro & Wasserman 1986). Past about
thirteen Earths it falls in, its grains are pressed into a heavy field, it reaches the
ceiling of loop quantum cosmology (Ashtekar, Pawlowski & Singh 2006) and flips onto a
plateau, where space widens (Starobinsky 1980; Guth 1981) until a burst of heat. From U0
this is a black hole 24 cm across that lasts ~1e54 years and ends in a flash, as much
out as in. Inside runs a zone like ours:
elements, first light, and the black-hole ladder: L4 no hole yet, or none left; L3 has a
hole and has not eaten; L2 has eaten; L1 left alone (author's rule). When the push behind
the expansion has faded, what nothing holds any more goes back into U0 as grains or energy,
and each hole once it has evaporated (Hawking 1974). What is left is endless, still and at
zero: U0 again.

The round is joined in twelve links of formulas, each taking what the one before
gives, and held against 38 measured things; 27 fit, most of them as in the standard
account. It does not agree with the local
expansion rate (where two measurements contradict each other), with lithium (as no hot
start does), with the lopsided counts of far galaxies (disputed), nor, at 3.6 sigma, with the tilt of the first light once DESI's distances
are added. Joined is not proved: the loop as a whole is a hypothesis, and the seven
assumptions that it rests on are listed. Gaps that others have worked on are filled from
their work, with their names. V3.37 put every kind of galaxy on the ladder: of 32 kinds 29
find one rung, none finds two, 3 cannot be placed yet. V3.38 holds every measured number
against the latest results and says what each way of measuring takes for granted. The links
stay as they are.

Every load-bearing claim carries one of nine status tags ([Fact], [Fact-theory],
[Hypothesis], [Speculation], [Design], [Open], [Dead-end], [Auditor], [Bridge]); every mechanism is
attributed to its owning literature; dead ends are retained in failure logs.
Pre-registered falsifier lines (immutable, OSF DOI 10.17605/OSF.IO/CN3B4): F1 dark energy
(canonical thawing, no phantom crossing; DESI-Y5 ~2027), F2 black-hole spin (BHEX era),
F4 tensor band (0.0018–0.009; the chain forecasts r = 0.0039–0.0043, against the current
r < 0.034; to be decided in the middle of the 2030s), F5 the predicted ABSENCE of CCC-style Hawking points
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

(OSF → your project → **Files** → upload; then set the wiki/description + a component tag. Keep the exact phrase "Loop Mega Universe (LMU)" in the title so the search index links it to GitHub/Zenodo. The falsifier pre-registration CN3B4 is immutable and unchanged — F1–F6 thresholds did not change up to 3.38, so NO new registration is needed. 3.33 withdraws the *prediction* of F6, a tiny positive floor; its falsifying line stays, and the change is logged in the document before the data.)

- **Title:** `Loop Mega Universe (LMU): a cyclic black-hole cosmology framework — V3.38`
- **Files to upload:** `LMU_V3_38_consolidated.pdf` (and `.tex`); optionally `README.md`, `OPEN_PROBLEMS.md`, `STORY.md`.
- **Description / wiki (paste):** use the Zenodo description block above (§3).
- **License:** CC-BY-4.0 (Add-ons/Settings → License).
- **Related links (project → Settings or the wiki):**
  - GitHub: `https://github.com/wow116sk-collab/Loop-Mega-Universe`
  - Zenodo (concept DOI): `https://doi.org/10.5281/zenodo.20692157`
  - Pre-registration: `https://doi.org/10.17605/OSF.IO/CN3B4`
- **Tags (OSF supports free tags):** `cosmology`, `cyclic cosmology`, `black holes`, `dark energy`, `DESI`, `entropic time`, `Loop Mega Universe`, `LMU`.
- Keep the previous version's file too (OSF keeps a revision history per file if you upload with the same name; or add `_V3_38` in the filename, as done here).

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

1. Merge branch → main: V3.38 **ต้องอยู่บน `main` ก่อนทำข้อ 3** (tag `v3.38` จะถูกสร้างอัตโนมัติตอนกด Publish release ในข้อ 3)
2. GitHub: Settings → About → วาง Description + Website + Topics (ข้อ 1 — ข้อความใหม่ของ V3.38)
3. GitHub: Releases → Draft new release → ช่อง tag พิมพ์ `v3.38` → **Create new tag on publish** (target `main`) + Title/notes (ข้อ 2) + แนบ `LMU_V3_38_consolidated.pdf` → Publish
4. Zenodo: **ไม่ต้องอัพเอง** พอ Publish release แล้ว Zenodo เก็บเวอร์ชันใหม่ให้เองใต้ record เดิม (ข้อความมาจาก `CITATION.cff`) → เปิดดูว่า v3.38 ขึ้นแล้วและจด DOI ย่อย · อย่ากด New version ซ้ำ จะได้สองเวอร์ชัน
5. OSF: อัพ PDF (ข้อ 4) + ลิงก์ GitHub/Zenodo — **ไม่ต้องลงทะเบียน falsifier ใหม่** (เกณฑ์ไม่เปลี่ยน CN3B4 เดิม govern ต่อ)
