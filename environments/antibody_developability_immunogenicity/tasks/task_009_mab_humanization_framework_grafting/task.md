# Task: task_009_mab_humanization_framework_grafting

**Antibody Humanization and Framework Grafting with Binding Retention**

## Description

Humanize non-human (murine/rabbit) reference antibodies onto human germline frameworks while balancing OASis/germline humanness gain against Vernier-zone structural preservation and antigen-binding retention.

## Target

**Target:** 25 Paired Non-Human → Clinical Humanized Therapeutic mAbs (incl. mu4D5 → Trastuzumab [HER2, [PDB 1N8Z](https://www.rcsb.org/structure/1N8Z)] & A4.6.1 → Bevacizumab [VEGF-A, [PDB 1BJ1](https://www.rcsb.org/structure/1BJ1)])\
**Evaluated Property / Endpoint:** OASis humanness identity/percentile, Vernier back-mutation count, CDR RMSD retention\
**Reference Dataset:** BioPhi / Sapiens 25-pair clinical humanization benchmark + Hu-mAb\
**Antibody Format:** Paired VH/VL Fv / Fab\
**Objective:** Humanize murine/rabbit variable domains while preserving Vernier geometry and antigen binding

## Starting Inputs

- Load paired non-human parent VH/VL sequences, antigen complex structures (where available), and IMGT numbering.

## Design Constraints

- Keep clinical humanized reference sequences hidden during generation.
- Record every framework substitution and Vernier back-mutation explicitly.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Humanness gain | OASis identity & percentile, nearest human germline % | Scored with BioPhi / ANARCI. |
| Clinical recovery & structure | Framework recovery vs. clinical humanized mAb; CDR backbone RMSD (<1.0 A) | Evaluated post-freeze. |

Source references: Prihoda et al., *BioPhi* (*mAbs* 2022); Marks et al., *Hu-mAb* (*Bioinformatics* 2021).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_009_mab_humanization_framework_grafting/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_009_mab_humanization_framework_grafting/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_009_mab_humanization_framework_grafting/<run_id>/` and configuration under `config/tasks/task_009_mab_humanization_framework_grafting/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Do not collapse humanness and binding retention into a single unvalidated scalar.

## Repository traceability

- task_id: `task_009_mab_humanization_framework_grafting`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_009_mab_humanization_framework_grafting/reference.md)
- [Execution records](../../runs/task_009_mab_humanization_framework_grafting/)
