# Task: task_012_multi_liability_pareto_redesign

**Multi-Liability Pareto Developability Redesign with Binding Retention**

## Description

Given a reference antibody exhibiting at least two concurrent developability liabilities (e.g., high HIC + exposed CDR deamidation or high AC-SINS + low Tm), generate minimal variants (<=5 mutations) on the Pareto frontier of liability reduction and complex-interface preservation.

## Target

**Target:** Human PCSK9 (Proprotein Convertase Subtilisin/Kexin Type 9)\
**Reference Antibody:** Bococizumab (multi-liability clinical mAb: high HIC, high PSR, high AC-SINS, high ADA) — PCSK9 complex ([PDB 3SQO](https://www.rcsb.org/structure/3SQO) / clinical bococizumab Fab)\
**Evaluated Property / Endpoint:** Simultaneous improvement across >=2 developability axes + retained PCSK9 interface\
**Antibody Format:** Paired VH/VL Fab–antigen complex\
**Objective:** Generate <=5-mutation Pareto-optimal variants repairing multiple liabilities without losing target affinity

## Starting Inputs

- Load parent mAb–antigen complex, baseline developability profile, and editable non-paratope/peripheral-CDR mask.

## Design Constraints

- Maximum 5 point mutations relative to parent; preserve IMGT canonical framework and disulfide bonds.
- Evaluate all 5 TAP/developability dimensions so fixing one liability does not create a new red flag.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Pareto dominance | Number of non-dominated variants improving >=2 liabilities over parent | Compared at fixed mutation budget <=5. |
| Interface preservation | Complex ipTM/pAE, interface ddG, epitope contact retention (>=90%) | Matched against parent complex. |

Source references: Jain et al. (*PNAS* 2017); Raybould et al. TAP (*PNAS* 2019); FLAb2 (bioRxiv, Dec 2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_012_multi_liability_pareto_redesign/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_012_multi_liability_pareto_redesign/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_012_multi_liability_pareto_redesign/<run_id>/` and configuration under `config/tasks/task_012_multi_liability_pareto_redesign/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Report the full Pareto table and explicitly flag any candidate that worsens an unselected developability axis.

## Repository traceability

- task_id: `task_012_multi_liability_pareto_redesign`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_012_multi_liability_pareto_redesign/reference.md)
- [Execution records](../../runs/task_012_multi_liability_pareto_redesign/)
