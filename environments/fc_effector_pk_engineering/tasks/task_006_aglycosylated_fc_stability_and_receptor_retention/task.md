# Task: task_006_aglycosylated_fc_stability_and_receptor_retention

**Aglycosylated Fc Stabilization and Receptor-Engagement Engineering**

## Description

Assess and design mutations that restore CH2 conformational stability and selective FcγR engagement in N297-aglycosylated IgG1 Fc scaffolds (e.g., for microbial/yeast expression or uniform CMC).

## Target

**Domain Context:** Aglycosylated IgG1 Fc (N297A/Q/G or T299A) engineering\
**Evaluated Property / Endpoint:** CH2 thermal stability recovery and selective FcγR binding without N297 glycan\
**Molecular Format:** Aglycosylated human IgG1 Fc\
**Primary Reference / Dataset:** Published aglycosylated Fc variants (e.g., 299A-IYG, S298G/T299A, Jung et al. / Georgiou lab panels)\
**Objective:** Compensate for C'E-loop destabilization caused by N297 glycan removal

## Starting Inputs

- Load aglycosylated IgG1 Fc structures (e.g., PDB 3S7G) and glycosylated WT reference.

## Design Constraints

- Explicitly verify absence of N-X-S/T sequon at 297–299.
- Track C'E-loop RMSD and CH2 unfolding energy.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Stability recovery | CH2 folding ddG and C'E-loop RMSD | Compared to glycosylated WT and unstabilized N297A. |
| Receptor retention | FcγRIIA/IIIA and FcRn interface scores | Reported per receptor. |

Source references: Jung et al., *PNAS* 107:604 (2010); Sazinsky et al., *PNAS* 105:20167 (2008); *FcGPT* aglycosylated scaffold notes (2025/2026).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_006_aglycosylated_fc_stability_and_receptor_retention/reference.md).

## Expected Output

**Format:** `fc_engineering_bundle`\
**Directory after execution:** `results/task_006_aglycosylated_fc_stability_and_receptor_retention/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_006_aglycosylated_fc_stability_and_receptor_retention/<run_id>/` and configuration under `config/tasks/task_006_aglycosylated_fc_stability_and_receptor_retention/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Report aglycosylated expression benefits alongside residual CH2 Tm gaps.

## Repository traceability

- task_id: `task_006_aglycosylated_fc_stability_and_receptor_retention`
- Environment: `fc_effector_pk_engineering`
- [Benchmark reference](../../benchmark/definitions/task_006_aglycosylated_fc_stability_and_receptor_retention/reference.md)
- [Execution records](../../runs/task_006_aglycosylated_fc_stability_and_receptor_retention/)
