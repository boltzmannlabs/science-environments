# Task: task_003_scfv_linker_and_framework_stabilization_for_car

**scFv VH–VL Linker and Framework Stabilization Against Domain Swapping**

## Description

Optimize scFv domain orientation (VH-VL vs. VL-VH), linker sequence/length ((G4S)3, (G4S)4, Whitlow 218), and framework interface mutations (e.g., VH44–VL100 disulfide or framework grafting) to prevent domain-swapped oligomerization on the T-cell membrane.

## Target

**Domain Context:** Eliminating scFv misfolding and intermolecular domain swapping in CARs\
**Evaluated Property / Endpoint:** VH–VL interface packing energy, monomer stability, and surface patch reduction\
**Molecular Format:** scFv ectodomain (VH-VL and VL-VH orientations)\
**Primary Reference / Dataset:** Published CAR scFv framework-grafting & linker-stabilization panels (e.g., GD2/CD19 framework-swapped CARs)\
**Objective:** Stabilize monomeric scFv folding without perturbing CDR conformation

## Starting Inputs

- Load aggregation-prone parent scFv sequence/structure and candidate linker/orientation/framework designs.

## Design Constraints

- Keep CDR1–3 sequences fixed; restrict edits to linker, orientation, and declared framework/VH–VL interface positions.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Interface & fold stability | VH–VL interface energy, folding ddG, and CDR backbone RMSD (<0.8 A) | Compared across VH-VL vs. VL-VH and linker variants. |
| Patch reduction | Reduction in exposed hydrophobic/cationic patch area (PSH/PPC) | Proxy for reduced spontaneous CAR clustering. |

Source references: Landoni et al. (*Cancer Immunol Res* 2021) CAR scFv framework engineering; Chen et al. (*Nat Med* 2023).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_003_scfv_linker_and_framework_stabilization_for_car/reference.md).

## Expected Output

**Format:** `car_binder_bundle`\
**Directory after execution:** `results/task_003_scfv_linker_and_framework_stabilization_for_car/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_003_scfv_linker_and_framework_stabilization_for_car/<run_id>/` and configuration under `config/tasks/task_003_scfv_linker_and_framework_stabilization_for_car/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Evaluate both VH–VL and VL–VH orientations explicitly; orientation alone can alter CAR surface expression dramatically.

## Repository traceability

- task_id: `task_003_scfv_linker_and_framework_stabilization_for_car`
- Environment: `car_t_binder_design`
- [Benchmark reference](../../benchmark/definitions/task_003_scfv_linker_and_framework_stabilization_for_car/reference.md)
- [Execution records](../../runs/task_003_scfv_linker_and_framework_stabilization_for_car/)
