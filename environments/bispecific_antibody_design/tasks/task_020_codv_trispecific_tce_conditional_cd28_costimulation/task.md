# Task: task_020_codv_trispecific_tce_conditional_cd28_costimulation

**CODV-Ig Trispecific T-Cell Engager (TAA × CD3 × CD28) Quaternary Geometry and Conditional Co-Stimulation**

## Description

Evaluate and optimize a CODV-Ig trispecific T-cell engager co-targeting a tumor antigen (TAA), CD3 (Signal 1), and CD28 (Signal 2), verifying clash-free quaternary geometry, conditional CD28 co-stimulation without systemic superagonism, and multi-body occupancy plateau stability.

## Target

**Targets:** Tumor-associated antigen (e.g., CD38 / HER2) × CD3ε × CD28\
**Format:** Asymmetric CODV-Ig trispecific (1 Fab + 1 CODV dual-variable arm on heterodimeric Fc)\
**Primary Reference / Dataset:** Wu et al. (*Nat Cancer* 2020, SAR442257 CD38×CD3×CD28 CODV-Ig) + 2022–2025 trispecific TCE multiscale QSP & geometry studies\
**Objective:** Ensure steric compatibility of all three arms, tune CD28/CD3 affinities for tumor-conditional activation, and suppress bell-shaped hook-effect drop-off

## Starting Inputs

- Load CODV-Ig trispecific structure/model, TAA/CD3/CD28 ectodomain complexes, and kinetic rate parameters.

## Design Constraints

- Verify zero steric clash between CD3 and CD28 bound simultaneously on the CODV arm (or verify intentional steric exclusion if cis-blocking is part of the safety mechanism).
- Maintain Fc silencing (e.g., IgG4-FALA or IgG1-LALA-PG) to prevent FcγR-driven target-independent T-cell activation.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Quaternary geometry | Heavy-atom clash count (0) and TAA–CD3 / TAA–CD28 inter-paratope span (nm) | Evaluates simultaneous immunological synapse bridging. |
| Conditional co-stimulation | ODE tumor-bound vs. peripheral T-cell-only Signal 1+2 occupancy ratio | Quantifies safety margin against systemic CD28 superagonism. |
| CODV developability | CODV linker pLDDT/stability, SAP hydrophobic patch, and asymmetric charge dipole | Screens manufacturability of the 3-specificity construct. |

Source references: Wu et al., *Nature Cancer* 1:86 (2020); CODV-Ig trispecific & multiscale QSP studies (2022–2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_020_codv_trispecific_tce_conditional_cd28_costimulation/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_020_codv_trispecific_tce_conditional_cd28_costimulation/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_020_codv_trispecific_tce_conditional_cd28_costimulation/<run_id>/` and configuration under `config/tasks/task_020_codv_trispecific_tce_conditional_cd28_costimulation/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_020_codv_trispecific_tce_conditional_cd28_costimulation`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_020_codv_trispecific_tce_conditional_cd28_costimulation/reference.md)
- [Execution records](../../runs/task_020_codv_trispecific_tce_conditional_cd28_costimulation/)
