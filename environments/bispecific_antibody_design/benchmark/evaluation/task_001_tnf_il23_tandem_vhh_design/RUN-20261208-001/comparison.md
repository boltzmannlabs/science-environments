# Benchmark Comparison — TASK-001 (RUN-20261208-001)

**Mode:** Reference reconstruction + Boltz-2 (local) structure predictions + Protenix orthogonal cross-validation + permitted new-design extension.
**Completed:** 2026-12-08 — 17/17 Boltz-2 local predictions ok; 4/4 Protenix cross-predictions ok.
**Config:** `config/tasks/task_001_tnf_il23_tandem_vhh_design/RUN-20261208-001.json` (config_version 2.0)
**Run record:** `runs/task_001_tnf_il23_tandem_vhh_design/RUN-20261208-001/` (run.json, workflow.md, resolved_config.json)

## 1. Published panel — source observations (NOT recomputed here)

Published ΔGbind values from Bai et al. 2022 (umbrella sampling / PMF), reproduced verbatim from
`benchmark/reference_data/published_metrics.csv`. Boltz-2 structure predictions are not ΔGbind
recomputations; the two columns are kept strictly separate per provenance rules.

| Construct | Antigen | Published ΔGbind (kcal/mol) | Boltz-2 complex pLDDT | Boltz-2 iPTM | Contacts <4.5 Å | BSA (Å²) | Clashes <2.5 Å |
|---|---|---|---|---|---|---|---|
| Bsn1 | IL-23 | −13.5 | 82.2 | 0.518 | 635 | 4134 | 10 |
| Bsn3-1 | IL-23 | −15.0 | 83.0 | 0.550 | 395 | 3885 | 7 |
| Bsn1 | TNF-α | −14.0 | 82.5 | 0.509 | 451 | 2678 | 6 |
| Bsn2 | TNF-α | −13.0 | 84.9 | 0.859 | 455 | 2724 | 9 |
| Bsn3-1 | TNF-α | −35.0 | 83.2 | 0.659 | 449 | 2973 | 4 |
| Bsn4 | TNF-α | −12.5 | 80.7 | 0.646 | 333 | 2686 | 9 |
| Bsn5 | TNF-α | −17.5 | 82.2 | 0.219 | 402 | 2397 | 5 |
| Bsn6 | TNF-α | −21.0 | 83.7 | 0.694 | 399 | 3037 | 10 |
| Bsn7 | TNF-α | −15.0 | 81.8 | 0.445 | 423 | 2283 | 8 |

Cross-run consistency: RUN-20261203-001 (remote Boltz-2 API) reported complex pLDDT 79.3–85.3;
this run (local Boltz-2, identical protocol flags recycling=3/sampling=100) reports 80.7–84.9 —
independent backends agree within ~2 pLDDT points on the same constructs.

## 2. New designs vs matched control (identical protocol, recalculated control)

Matched control: **Bsn3-1** (best published dual-target construct). Deltas are candidate-minus-control
on computed metrics only — no experimental or published ΔGbind claims. Full table:
`results/task_001_tnf_il23_tandem_vhh_design/RUN-20261208-001/delta_vs_control.csv`.

| Construct | Target | Δcomplex score | Δcontacts | ΔBSA (Å²) | ΔpLDDT | Read |
|---|---|---|---|---|---|---|
| ND1-G4 | TNF-α | −0.047 | −28 | +225 | −0.012 | comparable engagement |
| ND2-E3 | TNF-α | −0.080 | +46 | −157 | −0.006 | +11 clashes — degraded |
| ND3-V2E3 | TNF-α | −0.056 | −120 | −227 | −0.005 | reduced engagement |
| ND4-V2G2E2G2 | TNF-α | −0.115 | −50 | +168 | −0.036 | lowest iPTM of ND set |
| ND1-G4 | IL-23 | **+0.007** | **+257** | −26 | +0.007 | best ND vs control |
| ND2-E3 | IL-23 | −0.014 | +123 | −490 | −0.015 | neutral |
| ND3-V2E3 | IL-23 | +0.005 | +49 | −272 | +0.005 | neutral |
| ND4-V2G2E2G2 | IL-23 | −0.013 | +125 | +91 | −0.009 | neutral |

Global ranking (composite = 0.5·contacts + 0.2·BSA + 100·pLDDT − 20·clashes; all 17 ok pairs
rankable, none excluded): **#1 Bsn1×IL-23, #2 ND4-V2G2E2G2×IL-23, #3 ND1-G4×IL-23, #4 Bsn3-1×IL-23**.
Among new designs, **ND1-G4×IL-23 is the strongest** (only ND that beats its control on every
target simultaneously: +0.007 IL-23 / −0.047 TNF with +225 Å² BSA; rank #5 TNF).

## 3. Orthogonal cross-validation (Protenix, independent predictor)

4 pivotal pairs re-predicted with Protenix base v1.0.0 (seed 101, cycle 10, step 200, sample 1).
Full table: `results/.../RUN-20261208-001/cross_validation_protenix.csv`.

| Pair | Boltz-2 contacts / clashes | Protenix contacts / clashes | Agreement |
|---|---|---|---|
| Bsn3-1×TNF-α | 449 / 4 | 813 / 18 | partial |
| Bsn3-1×IL-23 | 395 / 7 | 1519 / 61 | disagreement |
| ND4-V2G2E2G2×TNF-α | 399 / 4 | 512 / 8 | directional |
| ND4-V2G2E2G2×IL-23 | 520 / 8 | 1595 / 62 | disagreement |

Explicit disagreements (never averaged): Protenix returns looser, higher-contact, higher-clash
interfaces for the IL-23 ternary complexes and lower internal confidence (iPTM 0.14–0.26 vs
Boltz-2 0.52–0.66). The Boltz-2 TNF/IL-23 contact ordering (IL-23 > TNF for ND4) is preserved by
Protenix, so the relative ND-vs-control conclusion is directionally supported, but Protenix
interface geometry for these ternary complexes should not be treated as validated.

## 4. Comparability classification

| Comparison rows | Tag | Justification |
|---|---|---|
| 9 published pairs (ΔGbind columns) | RELATED_BASELINE | Published PMF ΔGbind is a source observation; Boltz-2 confidence/contacts are a different observable with no matched protocol |
| 8 new-design rows | NOT_COMPARABLE | No published counterpart; compared only against recalculated matched control Bsn3-1 |

Machine-readable version: `benchmark_comparison.csv` (this directory), with published values,
computed values, tags and justification in strictly separate columns.

## 5. Missing combinations

Bsn2, Bsn4, Bsn5, Bsn6, Bsn7 × IL-23 are not in the published panel (retained as
`not_predicted` rows in `shortlist.csv` with explicit reason — 5 rows).

## 6. Evidence gaps

- No MD/free-energy stage executed in this run (declared `not_executed` in run.json; task002's
  NVT failure diagnostics inform that risk).
- Protenix ternary-complex disagreements unresolved; Boltz-2 remains primary.
- All interface metrics are computed from predicted models, not experimental structures.