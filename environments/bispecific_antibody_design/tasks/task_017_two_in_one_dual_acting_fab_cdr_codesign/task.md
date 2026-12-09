# Task: task_017_two_in_one_dual_acting_fab_cdr_codesign

**Two-in-One / Dual-Acting Fab (DAF) Multi-Objective CDR Co-Design (HER2 + VEGF bH1 Series)**

## Description

Perform multi-objective CDR co-design and mutation-effect ranking on a Dual-Acting Fab (DAF / 'two-in-one' antibody) whose single Fv binds two structurally unrelated antigens (HER2 and VEGF, benchmarked on the Genentech bH1 / bH1-44 series) via CDR conformational plasticity.

## Target

**Targets:** Human HER2 and Human VEGF recognized by a single Fv binding site\
**Format:** Conventional IgG / Fab with dual-specific variable domain (bH1 / bH1-44 lineage)\
**Primary Reference / Dataset:** Bostrom et al. (*Science* 2009; *PLOS ONE* 2011, bH1 / bH1-44 HER2+VEGF crystal structures 3BE1 & 3BDY) + Genentech dual-DMS panels\
**Objective:** Optimize or rank CDR variants on the Pareto frontier of simultaneous HER2 and VEGF binding affinity without folding destabilization

## Starting Inputs

- Load bH1–HER2 (PDB 3BE1) and bH1–VEGF (PDB 3BDY) complex structures and parental Herceptin (trastuzumab) control.

## Design Constraints

- Score every variant against *both* HER2 and VEGF complexes independently; never optimize one antigen at the cost of destroying the other.
- Allow CDR loop conformational plasticity between the HER2-bound and VEGF-bound states.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Dual-interface Pareto | Predicted (ddG_HER2, ddG_VEGF) and non-dominated Pareto fraction vs. bH1 parent | Both targets reported explicitly. |
| DMS ranking | Signed Spearman rho against experimental dual-antigen DMS enrichment / affinity panels | Separate rho for HER2 and VEGF. |
| CDR plasticity & fold | CDR-L1/H3 RMSD between HER2-bound and VEGF-bound poses + Fv folding ddG | Captures dual-state structural accommodation. |

Source references: Bostrom et al., *Science* 323:1610 (2009); Bostrom et al., *PLOS ONE* 6:e17887 (2011); Genentech dual-specificity DMS studies.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_017_two_in_one_dual_acting_fab_cdr_codesign/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_017_two_in_one_dual_acting_fab_cdr_codesign/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_017_two_in_one_dual_acting_fab_cdr_codesign/<run_id>/` and configuration under `config/tasks/task_017_two_in_one_dual_acting_fab_cdr_codesign/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_017_two_in_one_dual_acting_fab_cdr_codesign`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_017_two_in_one_dual_acting_fab_cdr_codesign/reference.md)
- [Execution records](../../runs/task_017_two_in_one_dual_acting_fab_cdr_codesign/)
