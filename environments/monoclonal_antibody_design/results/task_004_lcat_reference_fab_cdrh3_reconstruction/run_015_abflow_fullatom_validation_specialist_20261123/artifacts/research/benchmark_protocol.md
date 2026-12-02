# Benchmark protocol and evaluation plan — task_004 (LCAT / 5BV7 CDR-H3 reconstruction)

Campaign: `fresh_mab_campaign_20261120T071458Z` · Phase: research/readiness (benchmark definition, pre-execution)
Prepared by: monoclonal-benchmark-analyst (subagent run `sa-2-e2a624d5`) · Date: 2026-11-20 (UTC)

## Provenance

| Evidence | Locator | Hash (sha256) / ID |
| --- | --- | --- |
| Task spec | `.../tasks/monoclonal_antibody_design/task_004_lcat_reference_fab_cdrh3_reconstruction.md` | (read this session) |
| Benchmark reference | `.../benchmark/monoclonal_antibody_design/task_004_lcat_reference_fab_cdrh3_reconstruction/reference.md` + `comparison.md` (prior runs, reference-only) | (read this session) |
| AbFlow paper v2 HTML (Sec 5.2 + App C verbatim passages) | https://arxiv.org/html/2602.07084v2 → local extraction | html `5664d40b146f52ae0bf2b48661985c7c170a68941ed9f94d61f976d892e424`; txt `342eee45ec55304b05849339a84aa8d0a527550c93525619af55a780ce79f545` |
| AbFlow evaluator code | `/home/boltzmann10/lcat_task004/AbFlow` (`cal_metrics.py`, `evaluation/*`, `configs.py`) | git `df39b478800e5117d4e58cd08b714755ec3d6ad2` (2026-03-10) |
| RAbD manifest | `/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test.json` | `2d5ef8b569aa265b786b749be25496aee49144c412686c6016d1c471c084acd9` (60 JSONL entries; index 0 verified: `pdb=5bv7, heavy=C, light=B, antigen=[A], numbering=imgt, pre_numbered=true`) |
| Native complex | `/home/boltzmann10/lcat_task004/5BV7.pdb` | `1dcf9fb069162547fe3cef527af3e82692f35f50a9a4a92d99392052bf8cc905` |

Case facts (verified against manifest + intake record): native CDR-H3 = IMGT 105–117, 19 residues incl. insertions 111A–C/112A–C, sequence `AREGAAVRSFYYSYYGMDV`; target = human LCAT L4F/N5D construct. Fresh runs must rebuild and re-verify the masked input from the current `5BV7.pdb` (do not copy the old gate).

---

## 1. Per-metric definitions (endpoint table)

All metrics compare a **generated full-atom candidate** against the **native 5BV7 reference** under IMGT numbering (chains C=heavy, B=light, A=antigen). Two evaluation tracks exist and must never be mixed: **Track-H3** (this task: CDR-H3 only redesigned; framework/antigen native) and a **separate multi-CDR track** (only if declared). Direction: ↑ higher is better; ↓ lower is better.

| # | Metric | Meaning | Atoms | Region / correspondence | Alignment / frame | Tool + version (primary) | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1a | AAR (CDR-H3) | Sequence recovery over masked H3 positions | n/a (sequence) | IMGT 105–117 (19 res, insertions by residue ID+icode); model vs native position-wise | Position-wise by IMGT number; no alignment, **no cyclic/rotational matching** | AbFlow `cal_metrics.py` (repo commit `df39b47`), key `AAR H3` | ↑ |
| 1b | CAAR | Recovery restricted to H3 contact residues | n/a (sequence) | Contact set: native-frame H3 residues with min heavy-atom distance < **6.6 Å** to any native epitope residue (`configs.CONTACT_DIST=6.6`); contact set computed on **reference** (`ref_cplx.get_epitope()`, `dist_to` = nearest-atom) | Same position-wise rule; **cyclic handling: none** — no cyclic permutation or shift is applied or permitted; correspondence is strict IMGT position; length mismatch ⇒ non-comparable, flagged, not rotated | AbFlow `cal_metrics.py`, key `CAAR H3` | ↑ |
| 2a | RMSD-T1 ("Table 1 RMSD") | Placement-sensitive whole-structure deviation | Cα | All residues of heavy+light Fv (both antibody chains; antigen excluded) | **No superposition** — coordinates in native complex frame vs model frame (`compute_rmsd(..., aligned=False)`; code key misleadingly named `RMSD(CA) aligned`) | AbFlow `cal_metrics.py:112` | ↓ |
| 2b | RMSD-5.2 variant | As described in paper Sec 5.2 | Cα | "entire antigen–antibody complex" | **Kabsch alignment on CDR-H3 region**, then RMSD over the whole complex | Must be implemented fresh by MAIN and labeled `RMSD complex @H3-align` | ↓ |
| 2c | RMSD-AppC / H3-in-place | In-place CDR-H3 deviation | Cα | CDR-H3 loop only (19 res) | **No Kabsch** — absolute coordinates in complex frame | AbFlow `cal_metrics.py:120`, key `RMSD(CA) CDRH3 aligned` | ↓ |
| 2d | per-CDR Kabsch RMSD (multi-CDR track only) | Loop-geometry accuracy | Cα | Each CDR (IMGT H1 27–38, H2 56–65, H3 105–117; L1/L2/L3 same spans on light chain) | **Kabsch superposition per loop** (`compute_rmsd(..., aligned=True)`) | AbFlow `cal_metrics.py:119` | ↓ |
| 2e | Full-atom RMSD (Table 2 full-atom block; multi-CDR/full-atom track only) | Global all-atom deviation | All heavy atoms | Antibody (Fv) | Global Kabsch alignment | AbFlow evaluator; definition reported by MAIN at run time | ↓ |
| 3 | TM-score | Global Fv similarity | Cα | Antibody Fv only (H+L **merged into one chain** before scoring; antigen excluded) | TM-score optimal superposition, normalized by reference length | `evaluation/TMscore` binary (Zhang & Skolnick static build bundled in repo) via `evaluation/tm_score.py` | ↑ |
| 4 | lDDT | Local all-atom distance agreement to reference | All atoms (default; `-c` backbone-only exists but is NOT used) | Antibody Fv only, chains merged to one; reference = native 5BV7 | Superposition-free; inclusion radius per lddt binary defaults | external `lddt` binary with `-x` via `evaluation/lddt.py`, key `LDDT` (parse `Global LDDT score`) | ↑ |
| 5 | DockQ (Table 1 form) | Interface placement quality of H3 vs antigen | All atoms | Pseudo-complex: antigen chain(s) vs **CDR-H3-only "chain"** (`cdrh3_only=True`, "consistent with HERN") | DockQ's own optimal chain superposition; `-native_chain1 C -no_needle` | `DockQ/DockQ.py` standalone (Wallner lab, v1-lineage, exact version to be recorded in-run) via `evaluation/bak_dockq.py` | ↑ |
| 5b | DockQ v2 (secondary, labeled) | Updated multimer DockQ | All atoms | Same pseudo-complex or full complex (state which) | DockQ v2 defaults | Official DockQ v2 (Mirabello & Wallner 2024); **expected to differ** (paper: 0.423 v1 vs 0.339 v2 aggregate) | ↑ |

Common requirements: valid chain/residue correspondence map (C/B/A; IMGT number + insertion code) recorded per candidate; missing reference residues ⇒ metric **unavailable, not zero**; exceptions in the evaluator set DockQ to 0 by default — MAIN must instead record the failure and exclude, not zero.

Units: AAR/CAAR/TM/lDDT/DockQ dimensionless; RMSD in Å. Aggregation: per-candidate values first; per-workflow mean±SD over the frozen candidate pool (n reported); n=1 tracks reported as single values without SD.

---

## 2. Resolution of the Sec 5.2 vs Appendix C RMSD discrepancy

Verbatim primary text (arxiv 2602.07084v2, extraction hash above):

- **Sec 5.2 (Table 1 context):** "the RMSD reported here corresponds to the entire antigen-antibody complex after structural alignment of the CDR-H3 region. This alignment is performed to focus on the quality of the entire antibody structure."
- **Appendix C:** "RMSD: Calculates the Root Mean Square Deviation regarding the absolute coordinates of CDR-H3 without Kabsch alignment."

The two readings are **incompatible as a single definition** (align-then-whole-complex vs no-align-H3-only), and the released evaluator implements a **third, related variant**: `cal_metrics.py:112` computes whole-Fv (heavy+light) Cα RMSD **without** Kabsch, antigen excluded, no H3 alignment step.

**Binding resolution for this campaign:**

1. **Table 1 RMSD 8.25 ± 4.55 Å (60-case aggregate)** — scope: paratope-centric CDR-H3 task. The paper's own text is internally inconsistent, so **no exact-reproduction claim against 8.25 is permitted from any single computed variant**. MAIN computes all three variants (2a, 2b, 2c) per candidate and reports them as separate labeled columns; comparison to 8.25 is labeled *conditionally comparable (definition-ambiguous)*. The magnitude pattern across baselines (9–23 Å) is consistent with a frame-sensitive, non-loop-local measurement, i.e. variant 2a/2b, not the Kabsch-aligned per-loop form — this is context, not proof.
2. **Table 2 multi-CDR RMSDs (H1/H2/H3 = 0.63/0.55/1.83 Å; L1/L2/L3 = 0.64/0.25/0.65 Å)** — these are **per-CDR Kabsch-aligned Cα RMSDs** (variant 2d; magnitudes < 2 Å are only attainable with per-loop superposition). Applies **only** to a declared separate multi-CDR track, not to Track-H3 outputs.
3. **Table 2 full-atom RMSD 1.102 Å** — separate full-atom evaluation (variant 2e), again multi-CDR/full-atom track only.
4. **Never merge Table 1 and Table 2 RMSD scopes** in any table or claim; TM/lDDT/DockQ in Table 2's full-atom block (0.9707/0.8151/0.431) are likewise a different evaluation from Table 1's (0.9736/0.8522/0.423) and must be kept in separate columns.
5. A fresh Track-H3 run comparable to **Table 1** must produce: AAR-H3, CAAR-H3, TM-score, lDDT, DockQ(v1 H3-only), plus RMSD variants 2a/2b/2c. A declared multi-CDR run adds 2d/2e. Any statement of "matching the paper's RMSD" must name the variant and cite this section.

---

## 3. Freeze protocol (binding, from task spec + intake constraints)

1. **Information barrier:** native CDR-H3 sequence, loop coordinates, and the native complex pose are withheld from all generation agents until freeze. Fresh masked input must be rebuilt from the current `5BV7.pdb` (hash above) with the audited procedure (chain C IMGT 105–117, 19 residues) and re-verified with a fresh gate record; the 2026-11-19 gate is provenance context only.
2. **Freeze before evaluation:** candidate sequences and the ranking (`shortlist.csv` with per-candidate sequence + structure hashes and eligibility flags) are written and hashed **before** any native-recovery metric is computed. The freeze manifest (file list + sha256) is a required artifact; post-freeze candidate edits invalidate the track.
3. **Reference-exposure record per run:** for every workflow run, record (a) reference is public (PDB 5BV7) — this is **not** a blind benchmark; (b) whether the generator/checkpoints may have trained on 5BV7 or homologs (AbFlow RAbD split membership means the case is in the *test* manifest, but training-overlap auditing is out of scope — record as unverified exposure); (c) which files/agents touched native data and when (before/after freeze). A copied reference is not a design; identity-to-native candidates are flagged in the shortlist.
4. **Ranking immutability:** selection orders frozen at step 2; retrospective score extrema may be reported as highlights only, never as selection records.
5. Prior runs run_001–004 are **reference-only context**; no prior number may be relabeled as a fresh result.

---

## 4. 5BV7-specific evaluation caveats

- **No per-case expected values exist.** Every published number in the benchmark reference (Tables 1–2) is a mean±SD over **60 RAbD complexes**. There is **no published 5BV7-specific AbFlow value**; none may be invented or interpolated (e.g., "expected ≈8.25 Å for 5BV7" is prohibited).
- **n=1 case:** a single-case result cannot establish or refute the 60-case mean or SD; no z-score/significance claim against the aggregates is valid from one case. Aggregates serve only as labelled context bands in `benchmark_comparison.csv`.
- **Conditional comparability:** fresh 5BV7 results are *conditionally comparable* to Table 1 aggregates only if metric definitions (Sec 1–2), chain mapping, IMGT numbering, contact threshold (6.6 Å) and tool versions match; RMSD comparison additionally carries the definition ambiguity (Sec 2).
- Prior-run 5BV7 numbers in `comparison.md` (e.g. H3-in-place RMSD 14.47 Å, DockQ 0.889) are prior-campaign measurements under the same evaluator lineage — context only; differences between fresh and prior AbFlow numbers reflect sampling/seed, not method change, unless code commit differs (record it).
- Reconstruction accuracy (AAR/CAAR/RMSD/TM/lDDT/DockQ) does **not** establish LCAT binding affinity or agonist activity; no predicted-KD or composite score is introduced.
- lDDT here is agreement-to-reference, not model confidence (pLDDT); keep the two explicitly separate in all reports.

---

## 5. Measurements MAIN must produce (and expected-missing list)

**Required (Track-H3, per frozen candidate + per-workflow aggregate):**

1. `AAR_H3`, `CAAR_H3` (6.6 Å reference-frame contact set; report contact-residue count and identities).
2. RMSD variants: `RMSD_fv_inplace_Å` (2a), `RMSD_complex_H3align_Å` (2b, fresh implementation), `RMSD_h3_inplace_Å` (2c).
3. `TMscore_fv`, `lDDT_fv_allatom` (evaluator defaults; merged-chain caveat noted).
4. `DockQ_v1_h3only` (native evaluator) and `DockQ_v2_secondary` (official DockQ v2, labeled; full-complex form recorded).
5. Interface contacts and clashes (task spec requires; define contact ≤ 6.6 Å or state alternative) + constraint compliance (edits outside mask, pairing, CDR boundaries; invalid-structure rejection reasons).
6. Provenance per candidate: input/output hashes, tool+version+commit, freeze manifest linkage, reference-exposure record, sample counts, seeds.
7. Deliverables in `lcat_results/` per task spec: `designed_sequences.fasta`, `metrics.json` (definitions + provenance embedded), `shortlist.csv` (frozen), `benchmark_comparison.csv` (fresh values vs labeled aggregates), `report.md`.

**Declared separate multi-CDR track only (if executed):** per-CDR Kabsch RMSDs (2d) and full-atom endpoints (2e) with Table 2 aggregate column kept separate.

**Expected to be missing / unavailable (report as such, never as zero):**

- Paper's exact Table 1 RMSD definition (unresolved ambiguity, Sec 2) ⇒ exact-reproduction claim unavailable.
- DockQ v1 sub-version match to the paper's runs (paper cites both 2016 and 2024; Table 1 numbers are v1-form, v2 = 0.339 aggregate) ⇒ record bundled `DockQ.py` version in-run.
- Published 5BV7-specific values ⇒ unavailable by construction.
- Training-overlap audit for AbFlow vs 5BV7 ⇒ unverified; recorded exposure.
- Experimental affinity/agonism endpoints, biophysical developability measurements ⇒ not applicable to this computational task (out of scope, not "failed").
- SD on n=1 tracks ⇒ undefined.

---

## Uncertainties and blockers

- **RMSD-definition ambiguity (main scientific uncertainty):** resolved operationally (compute 2a/2b/2c, label, cap claims) but not resolvable to a single paper-true definition from the v2 manuscript alone; authors' code behavior (variant 2a) is the closest reproducible anchor.
- Bundled binary provenance (`TMscore`, `lddt`, `DockQ.py` exact versions) not yet pinned inside the AbFlow tree; MAIN must capture `--version`/file hashes at evaluation time.
- `merge_to_one_chain` side effect: TM/lDDT treat Fv as a single chain (includes H–L interface distances); flagged as definition caveat, not an error.
- Evaluator swallows DockQ exceptions to 0 — protocol overrides this (record and exclude).
- No blockers to protocol adoption; execution blocker for generation stage (GPU lock contention) is MAIN's to manage per intake GPU protocol.

**Next MAIN action:** rebuild + re-verify the fresh masked input, execute reviewed Track-H3 workflows under the freeze protocol, then compute the Section 5 measurement set with this protocol's definitions and versions; return native outputs for post-execution audit.
