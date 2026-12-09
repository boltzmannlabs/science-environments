# REPORT — TASK-001 TNF × IL-23 Tandem-VHH Bispecific Design (RUN-20261208-001)

**Task:** Reconstruct the published Bai et al. 2022 bispecific tandem-VHH panel, model all
construct–antigen complexes, screen developability, extend with permitted new linker/domain-order
designs, and evaluate against the published benchmark.
**Run:** RUN-20261208-001 · **Config:** config-version 2.0 (`resolved_config.json`) · **Date:** 2026-12-08
**Status:** completed (MD stage declared not_executed — see gaps).

## 1. Target dossier (summary)

- **TNF-α:** homotrimeric cytokine; benchmark panel uses the 5M2J chain A monomer ectodomain as
  the binding-competent unit (chain D = VHH2 reference paratope context). Single antigen chain B
  in predictions.
- **IL-23:** heterodimer p19/p40 (4GRW chains A/B; chain F = 37D5 paratope context). Modeled as
  ternary complex construct + p19 (chain B) + p40 (chain C).
- **Architecture:** tandem VHH, two ~115-aa domains joined by G/S-rich linkers (G2–G6, E2–E5,
  V2E3/G2E2G2 variants). Both heads must reach both antigens unobstructed.
- **Protected regions:** VHH2 paratope substitutions E50M/T53F and 37D5 substitutions Y31W/Y108W
  are byte-identical across all constructs (asserted programmatically by `code/verify_and_build.py`
  → `verification_report.json`). **Permitted edit mask: linker sequence and domain order only.**

## 2. What was calculated

| Workflow | Backend | Output |
|---|---|---|
| 1 — Reference reconstruction | verified source sequences (5M2J, 4GRW; Bai et al. 2022 Tables 4–5) | `candidates.csv`, `sequences.fasta`, `verification_report.json` — 11 constructs, all assertions passed |
| 2 — Primary structural modeling | **Boltz-2 local** (mosaic-local env, `--use_msa_server`, recycling=3, sampling=100, GPU) | 17/17 complexes ok (9 published pairs + 8 new designs) → `boltz2_predictions/`, `predictions.csv` |
| 2b — Interface analysis | gemmi + freesasa (Shrake–Rupley) + NumPy contact routines | `metrics.csv`, `pair_analysis.json`: per-region pLDDT, contacts <4.5 Å per head/linker × antigen chain, clashes <2.5 Å, per-region + total BSA, head→target mapping, intra-tandem N–C min distance |
| 3 — Orthogonal cross-validation | **Protenix base v1.0.0** (seed 101, cycle 10, step 200, sample 1) on 4 pivotal pairs | `cross_validation_protenix.csv`, appended rows in `model_agreement.csv` |
| 4 — New-design extension + matched controls | identical protocol, control Bsn3-1 recalculated | `shortlist.csv` (ranked, exclusions), `delta_vs_control.csv` |
| 5 — Developability | transparent sequence heuristics (no external predictors) | `developability.csv` — all 11 constructs risk=low: net charge +1.1, GRAVY ≈ −0.35, even Cys parity (one conserved VHH disulfide per domain), 4 deamidation + 2 isomerization motifs (paratope-tolerated positions), linker composition GS-only as designed |
| 6 — Benchmark join (frozen first) | provenance-separated | `benchmark_comparison.csv` + `comparison.md` under benchmark/evaluation |

## 3. Results

### 3.1 Reference panel (9 published pairs)
All predicted successfully. Complex pLDDT 80.7–84.9; independent local-vs-remote agreement with
RUN-20261203-001 within ~2 points. Highest-confidence TNF model: Bsn2 (pLDDT 84.9, iPTM 0.859).
Bsn3-1 (published best dual-target, ΔGbind −35.0 TNF / −15.0 IL-23) models cleanly with the fewest
clashes of the panel on TNF (4).

**No correlation is claimed between Boltz-2 confidence and published ΔGbind** — structural
confidence is not a binding-affinity observable (RELATED_BASELINE tag in `benchmark_comparison.csv`).

### 3.2 New designs vs matched control (Bsn3-1, identical protocol)
- **ND1-G4 (37D5-VHH2, G4)** is the best new design: only ND beating its control on IL-23
  (+0.007 score, +257 contacts) while retaining TNF engagement (+225 Å² BSA vs control).
- ND2-E3: TNF interface degraded (+11 clashes vs control) — rejected.
- ND3-V2E3: reduced engagement on both targets — neutral/negative.
- ND4-V2G2E2G2: #2 global on IL-23 (rank 2/17) but weakest TNF iPTM (0.227) of the ND set.
- Global composite ranking top-3: Bsn1×IL-23 (1026), ND4-V2G2E2G2×IL-23 (977), ND1-G4×IL-23 (942).
  All 17 ok pairs rankable; 5 not_predicted rows (published panel lacks Bsn2/4/5/6/7×IL-23) retained
  with explicit reasons.

### 3.3 Cross-predictor agreement (explicit disagreements, not averaged)
Protenix re-predictions preserve the ND-vs-control directional conclusion on TNF (contacts 512 vs
449 for Bsn3-1) but produce looser, clash-heavy interfaces on the IL-23 ternary complexes
(1519–1595 contacts, 61–62 clashes <2.5 Å; iPTM 0.14–0.26 vs Boltz-2 0.52–0.66). Boltz-2 remains
the primary basis for ranking; Protenix IL-23 ternary geometry is flagged unvalidated.

## 4. Selection decision

**Shortlist recommendation: ND1-G4×IL-23 and ND1-G4×TNF-α** as the leading permitted new designs
(best matched-control delta, low developability risk, clash count 3 on TNF — lowest in the ND set),
with **Bsn3-1** retained as the published reference benchmark and **Bsn1×IL-23** as the highest
composite-scoring model overall. ND2-E3 excluded (TNF clash increase). Exclusions and all failed
rows are retained in `shortlist.csv`.

## 5. Evidence gaps / limitations

1. **No MD or free-energy stage executed** (`run.json` stage_status `md_simulation: not_executed`).
   Interface rankings rest on single-model static predictions; the task002 NVT-failure diagnostics
   document the equilibration risk that motivated deferring this stage.
2. Protenix Boltz-2 disagreements on IL-23 ternary complexes unresolved (see 3.3).
3. Published ΔGbind values are source observations only; nothing here recomputes or validates them.
4. Developability screen is heuristic (sequence-level); no aggregation/viscosity predictor ran.
5. All metrics derive from predicted models, not experimental structures.

## 6. Artifact map

- Run record: `runs/task_001_tnf_il23_tandem_vhh_design/RUN-20261208-001/` — `run.json`,
  `workflow.md`, `resolved_config.json`, `input_manifest.json`, `verification_report.json`,
  `code/` (verify_and_build, run_boltz2, analyze_predictions, cross_validate_protenix,
  rank_and_evaluate, developability, constructs.json), `logs/`, `boltz2_predictions/` (17),
  `protenix_predictions/` (4), `md/RUN-20261208-001.json`.
- Scientific outputs: this directory — `candidates.csv`, `sequences.fasta`, `metrics.csv`,
  `predictions.csv`, `pair_analysis.json`, `developability.csv`(+json), `shortlist.csv`,
  `delta_vs_control.csv`, `model_agreement.csv`, `cross_validation_protenix.csv`, `provenance.json`.
- Benchmark evaluation: `benchmark/evaluation/task_001_tnf_il23_tandem_vhh_design/RUN-20261208-001/`
  — `comparison.md`, `benchmark_comparison.csv`.
- Previous runs (RUN-20261203-001, task_002, task_003) untouched. No git commit/push performed.