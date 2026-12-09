# Task: task_010_tce_cd3_affinity_attenuation_and_crs_window

**T-Cell Engager (TCE) Anti-CD3 Arm Affinity Attenuation for CRS Mitigation**

## Description

Design and rank controlled CDR point mutations on a high-affinity anti-CD3ε arm (e.g., SP34 / UCHT1 lineage) to attenuate CD3 affinity by 10- to 100-fold (target ddG +1.3 to +2.8 kcal/mol) without destabilizing the Fab/scFv fold, widening the therapeutic window between tumor lysis and Cytokine Release Syndrome (CRS).

## Target

**Targets:** Human/cynomolgus CD3ε (T-cell receptor complex) paired with a tumor-associated antigen arm\
**Format:** Anti-CD3 Fab or scFv arm in an Fc-silenced bispecific TCE\
**Primary Reference / Dataset:** Systematic CD3 affinity-attenuation panels (*Expert Opin Drug Discov* 2025; clinical BCMA×CD3 and HER2×CD3 TCE programs)\
**Objective:** Hit a calibrated intermediate CD3 affinity window (rather than maximizing affinity) while preserving human/cyno cross-reactivity

## Starting Inputs

- Load anti-CD3ε–CD3 complex structure (human and cyno CD3ε sequences) with declared CDR editable mask.

## Design Constraints

- Target controlled positive ddG (+1.3 to +2.8 kcal/mol relative to WT); reject complete knockouts (ddG > +4.5 kcal/mol).
- Maintain human/cynomolgus CD3ε cross-reactivity gap <1.0 kcal/mol and folding ddG < +1.0 kcal/mol.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Attenuation accuracy | Fraction of designed variants landing in target +1.3 to +2.8 kcal/mol ddG window | Ensemble-scored (FoldX + Rosetta/StaB-ddG/Boltz-2). |
| Ranking vs. kinetics | Signed Spearman rho against experimental CD3 K_D / k_off attenuation series | Evaluated on published mutant panel. |
| Cyno cross-reactivity | |ddG(human CD3ε) - ddG(cyno CD3ε)| (<1.0 kcal/mol) | Required for NHP toxicology translation. |

Source references: CD3 affinity-attenuation review (*Expert Opin Drug Discov* 2025); Trinklein et al. (*mAbs* 2019) attenuated-CD3 TCEs; clinical BCMA×CD3/HER2×CD3 studies.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_010_tce_cd3_affinity_attenuation_and_crs_window/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_010_tce_cd3_affinity_attenuation_and_crs_window/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_010_tce_cd3_affinity_attenuation_and_crs_window/<run_id>/` and configuration under `config/tasks/task_010_tce_cd3_affinity_attenuation_and_crs_window/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_010_tce_cd3_affinity_attenuation_and_crs_window`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_010_tce_cd3_affinity_attenuation_and_crs_window/reference.md)
- [Execution records](../../runs/task_010_tce_cd3_affinity_attenuation_and_crs_window/)
