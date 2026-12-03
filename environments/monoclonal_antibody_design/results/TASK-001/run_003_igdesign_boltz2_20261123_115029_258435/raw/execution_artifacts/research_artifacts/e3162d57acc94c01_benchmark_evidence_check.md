# Independent benchmark-evidence check — task_001_her2_trastuzumab_interaction_optimization

**Campaign:** fresh_mab_campaign_20261120T071458Z · **Phase:** research_readiness
**Worker:** monoclonal-benchmark-analyst (leaf) · **Parent run:** sa-0-0c723197 · **This run:** sa-2-7dbd6b58
**Date:** 2026-11-20 (UTC)

---

## 1. Benchmark file read status

| File (exact literal path) | Read status | sha256 |
| --- | --- | --- |
| `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization/reference.md` | **READ (full)** | `8079220f98a363aec0c3feddd92e0104a30e02d39d7c937efa8ad4bf05d54309` |
| `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization/comparison.md` | **READ (full)** | `26fa31b102be8728b2c22ed461f405da88eaad11a3549aa717299a39956bea36` |
| Task file `.../tasks/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization.md` (context) | **READ (full)** | `7705b662eb7b48d02903c97d508b7d75119f88e544a4d8ec1efdbc701e6ff4ae` |

No denials. Both benchmark files were read in full; nothing below is guessed.

### 1.1 What reference.md publishes (metrics, units, roles)

**Source:** Ab-SELDON, JCIM (2026), DOI 10.1021/acs.jcim.5c01924 + SI (`.5c01924.s001`) + released optimization data (Zenodo 10.5281/zenodo.15803983). Provenance inside the archive: `ab_seldon_trastuzumab_optimization_tests/her2_test_data/analyses/energy/swap_001_diversityN.log` and `swap_001_randomN.log`, final records.

- **Metric:** final trastuzumab/HER2 interaction **REF15 scores in Rosetta Energy Units (REU)**; **lower is favorable within that protocol**.
- **Scope:** 8 runs per arm (diversity-guided and random), one final endpoint each. Best diversity: run 6 = **−94.8663 REU** (endpoint `FINAL_001_1n8z-frk-reduced_div6_000024.anarci`; initial −49.6996; Δ −45.1667). Best random: run 4 = **−92.6947 REU** (endpoint `FINAL_001_1n8z-frk-reduced_ran4_000015.anarci`; initial −48.9576; Δ reported −43.7370).
- **Role labeling: ALL published REU values are comparison controls only.** They are released per-run logs of the Ab-SELDON protocol on *its own* prepared structures; the file itself states the best endpoint "is not a universal pass threshold" and initial scores are per-run starting structures, not one universal trastuzumab baseline.
- Known internal discrepancy, disclosed in the file: the archive's `aligned_energies.csv` differs for some entries (e.g., random run 5 = −80.3354); the table consistently uses per-run logs. This is a source-internal provenance choice, not something MAIN can re-adjudicate remotely.

### 1.2 What comparison.md publishes

These are **saved historical local results** (run_001_antibmpnn_matched; AntiBMPNN; 40 generated / 38 unique / 8 candidates + predicted control), recorded with Boltz2-style confidence and Prodigy procedures: VH/VL ipTM (0–1, higher better), VH/VL predicted ΔG (kcal/mol, lower better), residue-ID overlap vs 1N8Z crystal contacts (0–6.2%), clash counts. Metric leaders: T001-C006 (VH ΔG −11.4, Δ −1.2 vs control), T001-C007 (VL ΔG −10.1, Δ −1.4), T001-C008 (VL ipTM 0.808, Δ +0.468). Saved shortlist ranked T001-C005 first — retained separately from retrospective leaders.

**Role labeling:** every value in comparison.md is a *prior-run local result measured against a predicted trastuzumab control*, not against the published REU controls and not a new-campaign result. Per the original assignment, old candidate outputs must never be relabeled as new results.

### 1.3 Arithmetic checks (computed from supplied numbers, this session)

- Best-by-arm selections: diversity best = −94.8663 (run 6) ✓; random best = −92.6947 (run 4) ✓ (recomputed as min over both 8-run columns).
- Δ checks: div6 −45.1667 ✓; C006/C007/C008 deltas vs control ✓.
- **One trivial discrepancy:** ran4 Δ reported −43.7370; −92.6947 − (−48.9576) = **−43.7371** (0.0001 REU rounding in the source). Record, do not "fix" the source.

---

## 2. Comparability boundaries: REF15 REU vs available local score families

Grounding: the campaign tool catalogs at `/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/catalog/` (`tool_catalog.json`: boltzmann 130 entries, tooluniverse 3028 entries, main_session 0; catalog sha256 `3954a6642bc5bbdb81d8cef0e64f8be097d09df87ff606efb2da4fd7572f27c0` for the Boltzmann file).

**Critical catalog fact: neither catalog contains an executable Rosetta/REF15 scorer.** ToolUniverse carries only PyRosetta *package metadata* ("requires an academic/commercial license, not on public PyPI"). Therefore REU endpoints cannot be reproduced or paired locally without a Rosetta execution path that is currently absent — any REU column in this campaign would have to come from MAIN running actual Rosetta elsewhere, or stay source-reported.

| Local family (actual catalog tool) | vs published REF15 REU | Why |
| --- | --- | --- |
| Boltz2 / Multimer confidence (ipTM, pLDDT, PAE; 0–1) — `Boltz2`, `Multimer_Structure_Prediction` | **INVALID as score comparison; context only** | Dimensionless prediction-confidence measures, not energies. No shared zero point, units, or physical meaning with REU. |
| ipSAE interface score — `ipsae-protein` | **INVALID as score comparison; context only** | Confidence-weighted interface measure from PAE/residue data of AF2-Multimer/Boltz2 bundles. Not an energy; different construct (needs matched structure+PAE ZIPs). |
| Prodigy ΔG — `Prodigy` | **INVALID for value/delta cross-comparison vs REU; at most directionally suggestive** | kcal/mol binding-affinity *estimate* from an empirical model on interfacial contacts. Different physical target (ΔG_bind estimate vs total REF15 complex score), different prepared state, no shared reference zero. A Prodigy delta and a REU delta may disagree in sign legitimately. |
| `stability-binding-ddg` (mutation ΔΔG) | **INVALID vs REU final scores; nearest local analog for *changes*** | Predicts mutation-induced binding ΔΔG — comparable in spirit to Ab-SELDON's final-minus-initial improvement, but a different model, units baseline and relaxed-state assumption. Never comparable to an absolute REU endpoint. |
| MD-derived energies — `MDS_openMM`, `MDS_Gromacs` | **INVALID** | Force-field (AMBER/GROMOS-family) energies on separately solvated/minimized systems; arbitrary zero per topology/preparation. Values depend on relaxation protocol, water/ions, and cutoffs that differ from Rosetta's. |
| Docking/Vina ligand scores — `Diffdock`, `Vina_*` | **INVALID (and wrong modality)** | Small-molecule pose scoring; not applicable to antibody–protein interface energy at all. |

**Directionally suggestive at best, never numeric evidence:** (a) sign of candidate-minus-reference *within one local family* under one protocol; (b) Prodigy ΔΔG vs REU improvement direction as a weak sanity signal. Any cross-family numeric statement (e.g., "our −1.2 kcal/mol beats their −45.17 REU") is meaningless: different zero points, different prepared/relaxed states, different score definitions and units.

**Additional boundary specific to this benchmark:** published REU come from Ab-SELDON's own prepared reduced-Frk structures (`1n8z-frk-reduced`) and its relaxation pipeline. Even a genuine Rosetta rerun on a differently prepared 1N8Z construct would not be numerically comparable without matching preparation; the benchmark file itself requires "match the exact candidate, run and score provenance."

---

## 3. Correct-comparison protocol for `benchmark_comparison.csv` (for MAIN)

Required columns per the task file: published value, new result, comparison scope, comparability decision. To keep rows honest:

1. **Identical protocol within any computed row.** Reference (unmodified trastuzumab) and every candidate scored by the *same* tool, same HER2 construct and preparation, same chain pairing/numbering map, same run settings. Candidate-minus-reference deltas only in the tool's own units.
2. **Comparability decision per metric, one of:** `comparable-matched-local` (new local reference vs new local candidates), `source-reported-control-only` (published REU row: value copied verbatim into the *published* column, new-result field stays empty or holds only a same-family local value if Rosetta actually ran), or `non-comparable` (any row that would pair REU with ipTM/ipSAE/Prodigy/MD numbers). A REU↔local pair must never compute a numeric delta.
3. **Published values never enter new-result fields.** REU endpoints (−94.8663, −92.6947, initials, per-run values) appear only as labeled comparison controls with source provenance (JCIM DOI + Zenodo + log paths).
4. **Provenance columns:** calculator tool + version, input structure/construct ID, preparation recipe, units, direction-of-favorability, and (for source rows) exact archive locator.
5. **Deltas and variability:** report per-sample variability where repeats exist; Ab-SELDON's 8-run spread (diversity −66.70 to −94.87; random −66.82 to −92.69) shows run-to-run spread of ~28 REU — single-endpoint comparisons against the best-of-8 are especially weak.
6. **Prior local results** (comparison.md values) enter only as historical context with their own run ID; they are not new-campaign results and not REU evidence.
7. **Direction consistency check:** REU lower-is-better; Prodigy ΔG lower-is-better; ipTM/ipSAE higher-is-better. CSV must state direction per metric to prevent sign errors.

**Evaluation-tool requirements for the scout** (from the actual catalog): `Boltz2` or `Multimer_Structure_Prediction` (confidence + PAE artifacts), `ipsae-protein` (interface scoring, needs matched structure+PAE ZIPs), `Prodigy` (ΔG + interface residues), `stability-binding-ddg` (mutation ΔΔG), optionally `MDS_*` and `Mol_Probity`/`RC_Plot` for geometry. If a REU-matched row is wanted, the blocker is the absent Rosetta executor (see §5).

---

## 4. What the benchmark does NOT establish (unavailable, not zeros)

- **No experimental affinity/function for any Ab-SELDON variant** — REU improvements are computational only; nothing in either file is measured wet-lab evidence for the variants or for trastuzumab itself.
- **No acceptance-threshold legitimacy** — the file explicitly denies the best endpoint is a universal pass threshold; there is no validated cutoff any new score must beat.
- **No REU reproduction path in-session** — no Rosetta/REF15 executor in either catalog (license-gated PyRosetta metadata only).
- **No native-complex geometry metric in the published data** — REU endpoints carry no DockQ/RMSD/epitope-overlap evidence; the only contact evidence is the *local* residue-ID overlap (0–6.2%), which is low and itself unvalidated as a similarity criterion.
- **No cross-arm paired statistics** — 8 runs per arm with no reported uncertainties; arm-level differences are descriptive.
- **Not available and not implied:** immunogenicity, developability, specificity, or any therapeutic-activity claim for published or new sequences.

Measurement classes kept separate throughout: **computed-this-campaign** (none yet — research phase) · **source-reported** (all REU values, prior local run_001 values) · **unavailable** (§4 list). Missing values are not zeros.

---

## 5. Uncertainties, blockers, next MAIN actions

**Uncertainties.** (1) JCIM/Zenodo artifacts were not independently retrieved this phase — REU values are trusted as transcribed in reference.md; the file's own disclosed log-vs-CSV discrepancy (random run 5) is unresolved at source. (2) The 0.0001 REU rounding difference in ran4 Δ (§1.3). (3) Whether Ab-SELDON's "interaction REF15 score" is the full complex total_score or an interface-term subset is not stated in the benchmark file — this affects even hypothetical Rosetta-vs-Rosetta comparisons; flag for MAIN if any Rosetta path ever appears. (4) Residue-ID overlap semantics (stored IDs vs 1N8Z crystal contact set) are only loosely defined in comparison.md.

**Blockers (affected stage: evaluation design).**
- **B1:** No executable Rosetta/REF15 tool in the Boltzmann (130) or ToolUniverse (3028) catalogs → REU-matched `comparable-matched-local` rows are impossible in this environment; REU stays `source-reported-control-only`. This is an environment fact, not a user decision to bypass.
- **B2:** Comparability decision column must default to `non-comparable` for every cross-family pairing; MAIN must not synthesize a mixed delta even if a raw Rosetta path appears later without matched preparation.

**Next MAIN actions.**
1. Adopt §3 as the `benchmark_comparison.csv` contract before any candidate scoring.
2. Execute evaluation with matched local families (Boltz2 confidence + `ipsae-protein` + `Prodigy`, optionally `stability-binding-ddg`) on reference and candidates under one preparation; record tool+version and units per row.
3. Keep published REU and prior run_001 values in provenance-labeled control columns only.
4. If REU-matched evidence is scientifically required, surface B1 to the user as an explicit approval/licensing decision; do not substitute a local family and label it comparable.

---

*Artifact provenance: this report was produced by reading the exact benchmark paths above (hashes in §1) and the campaign tool catalogs; arithmetic checks run in-session from the supplied numbers. No scientific execution, job submission, or file upload was performed.*
