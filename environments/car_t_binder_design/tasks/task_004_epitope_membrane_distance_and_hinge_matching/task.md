# Task: task_004_epitope_membrane_distance_and_hinge_matching

**Epitope Membrane-Proximity and CAR Hinge/Spacer Geometry Matching**

## Description

Compute the distance of a candidate scFv/VHH epitope from the target-cell plasma membrane and match it to an appropriate CAR spacer/hinge length (short CD8a/CD28 hinge vs. intermediate IgG4-CH3 vs. long IgG4-CH2CH3) to achieve the optimal ~13–15 nm immunological synapse gap for CD45 phosphatase exclusion.

## Target

**Domain Context:** Kinetic-segregation immunological synapse geometry for CAR-T activation\
**Evaluated Property / Endpoint:** Predicted inter-membrane synapse span (nm) and optimal spacer-class match\
**Molecular Format:** Binder–antigen ectodomain complex + membrane-anchor coordinates\
**Primary Reference / Dataset:** Published epitope-distance vs. spacer-length CAR benchmarks (e.g., ROR1, CD22, MUC1, HER2 proximal vs. distal epitopes)\
**Objective:** Prevent non-functional CAR constructs caused by epitope/spacer geometric mismatch

## Starting Inputs

- Load target ectodomain structure (with transmembrane stalk/C-terminus annotated) bound to candidate scFv or VHH.

## Design Constraints

- Account for both antigen stalk height and binder orientation (angle relative to membrane normal).
- Flag long IgG1/IgG4 CH2CH3 spacers that retain FcγR binding unless Fc-silenced.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Geometry accuracy | Predicted epitope-to-membrane distance (nm) and synapse span within 13–15 nm target | Benchmarked against published proximal/distal epitope cases. |
| Spacer recommendation | Exact match against experimentally optimal spacer class (short/medium/long) | Deterministic rubric. |

Source references: Hudecek et al. (*Cancer Immunol Res* 2015) ROR1 spacer tuning; Xiao et al. (*Nat Commun* 2022) synapse distance.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_004_epitope_membrane_distance_and_hinge_matching/reference.md).

## Expected Output

**Format:** `car_binder_bundle`\
**Directory after execution:** `results/task_004_epitope_membrane_distance_and_hinge_matching/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_004_epitope_membrane_distance_and_hinge_matching/<run_id>/` and configuration under `config/tasks/task_004_epitope_membrane_distance_and_hinge_matching/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Distinguish membrane-proximal epitopes (require longer flexible spacers) from membrane-distal epitopes (require short hinges).

## Repository traceability

- task_id: `task_004_epitope_membrane_distance_and_hinge_matching`
- Environment: `car_t_binder_design`
- [Benchmark reference](../../benchmark/definitions/task_004_epitope_membrane_distance_and_hinge_matching/reference.md)
- [Execution records](../../runs/task_004_epitope_membrane_distance_and_hinge_matching/)
