# TASK-003 — EGFR × MET Arm Optimization

## Metadata

- Task ID: TASK-003
- Environment: bispecific_antibody_design
- Status: planned

## Description

Tune the EGFR-recognition arm of an EGFR × MET bispecific. Score the published C225 panel, evaluate mutation-effect agreement and optionally design allowed variants under a declared attenuation, retention or improvement objective.

## Target

**Targets:** Human EGFR and MET\
**Reference Arm:** Cetuximab/C225 anti-EGFR variable domains\
**Reference Panel:** WT C225, C225-L, C225-M, C225-H1, C225-H2, C225-H3 and C225-H\
**Bispecific Context:** Source SEED architecture with a verified MET-recognition component

## Design Constraints

- Recover exact parent/variant sequences, mutations, EGFR structures, residue maps and scoring settings; variant names alone are insufficient.
- Score all seven panel rows without changing identity. Keep C225 distinct from later hu225 constructs and assays.
- Preserve the MET component, SEED architecture and protected residues in new designs. Assess complete constructs separately when reporting assembly properties.
- Freeze predictions before joining experimental labels. Keep C225-L unquantifiable and retain C225-M's predicted/measured sign disagreement.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
|---|---|---|
| Mutation effect | ΔΔG relative to WT | Preserve units/sign; negative source values indicate stronger predicted EGFR-arm binding. |
| Numerical reproduction | Difference from published ΔΔGcalc | Match source inputs/protocol; flexible-backbone or learned predictors are separate baselines. |
| Assay agreement | Pearson r, Spearman ρ, MAE and sign agreement | Use five finite mutants or six rows including WT; report the mask, counts and WT policy. |
| Bispecific preservation | MET arm, topology and allowed-edit audit | Arm scores do not establish joint binding or cell selectivity. |

Published values and detailed protocol: [task benchmark](../../benchmark/definitions/TASK-003-egfr-met-arm-optimization/reference.md). Source: [Sellmann et al., Table 1](https://doi.org/10.1074/jbc.M116.753491).

## Expected Output

**Format:** `bispecific_arm_optimization_bundle`\
**Directory:** `results/TASK-003-egfr-met-arm-optimization/<RUN-ID>/`

- Complete-panel `predictions.csv`, `candidates.csv`, `metrics.csv`, mutation maps, structures and native scores.
- `benchmark_comparison.csv`, `REPORT.md` and `provenance.json`; retain experimental labels and the evaluation mask separately.
- Complete paired sequences and edit/protected-region records for any new designs.

## Important Instructions

- Compare permitted new variants with recalculated controls under the declared design objective.
- Report small-panel uncertainty and related mutations. Newly calculated agreement statistics are evaluator outputs, not published correlation targets.
- Account for every panel row, retain failures and keep published/computed/experimental values distinct. Preserve settings, hashes, code and logs using the shared [run contract](../../runs/README.md).
