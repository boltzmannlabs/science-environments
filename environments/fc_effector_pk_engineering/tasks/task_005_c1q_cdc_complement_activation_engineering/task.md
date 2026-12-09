# Task: task_005_c1q_cdc_complement_activation_engineering

**C1q Binding and Hexamerization-Driven CDC Engineering**

## Description

Evaluate and design Fc variants that modulate C1q complement recruitment either directly at the CH2 C1q interface (e.g., K326W/E333S) or via Fc–Fc hexamerization interfaces (e.g., E345R/E430G).

## Target

**Target:** Human Complement C1q Globular Head & IgG1 Fc–Fc Hexamerization Interface\
**Reference Construct:** Human IgG1 Fc WT, E345R/E430G/S440Y (RGY hexamer), and K326W/E333S (direct C1q)\
**Reference Complexes:** [PDB 1HZH](https://www.rcsb.org/structure/1HZH) (hexameric IgG1) & [PDB 6FCZ](https://www.rcsb.org/structure/6FCZ) (IgG1–C1q)\
**Antibody Format:** Human IgG1 Fc monomer and hexameric ring assembly\
**Objective:** Engineer C1q recruitment and on-target Fc hexamerization without spontaneous solution aggregation

## Starting Inputs

- Load IgG1 Fc–C1q complex and hexameric IgG1 Fc crystal structure (PDB 1HZH / 4X4M).

## Design Constraints

- Flag spontaneous solution-phase hexamerization risk (aggregation liability) for hexamer-enhancing mutants.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| C1q interface | Predicted Fc–C1q ddG | Compared to WT and K326W/E333S. |
| Hexamerization & monomer safety | Fc–Fc contact ddG + solution aggregation risk | Distinguish antigen-bound hexamerization from solution self-association. |

Source references: Diebolder et al., *Science* 343:1260 (2014); Moore et al., *mAbs* 2:181 (2010).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_005_c1q_cdc_complement_activation_engineering/reference.md).

## Expected Output

**Format:** `fc_engineering_bundle`\
**Directory after execution:** `results/task_005_c1q_cdc_complement_activation_engineering/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_005_c1q_cdc_complement_activation_engineering/<run_id>/` and configuration under `config/tasks/task_005_c1q_cdc_complement_activation_engineering/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Explicitly note that cellular CDC also depends on antigen density and membrane distance.

## Repository traceability

- task_id: `task_005_c1q_cdc_complement_activation_engineering`
- Environment: `fc_effector_pk_engineering`
- [Benchmark reference](../../benchmark/definitions/task_005_c1q_cdc_complement_activation_engineering/reference.md)
- [Execution records](../../runs/task_005_c1q_cdc_complement_activation_engineering/)
