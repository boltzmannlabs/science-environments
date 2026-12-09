# Task: task_011_tce_2plus1_format_synapse_geometry_optimization

**2+1 Bispecific T-Cell Engager (Bivalent TAA × Monovalent CD3) Synapse Geometry**

## Description

Compare 1+1 and 2+1 (head-to-tail CrossMab vs. side-by-side) T-cell engager architectures on spatial reach, inter-membrane T-cell–tumor synapse span (~13–15 nm), steric clearance, and avidity-driven discrimination between high-density tumor cells and low-density healthy tissues.

## Target

**Targets:** Tumor-associated antigen (e.g., CEA / HER2) × CD3ε\
**Format:** Asymmetric 2+1 IgG-like TCE vs. 1+1 IgG-like TCE control\
**Primary Reference / Dataset:** 2+1 CEA/TAA×CD3 CrossMab/IgG-like TCE geometry optimization studies (Bacac et al. *Clin Cancer Res* 2016; 2022–2025 TCE geometry benchmarks)\
**Objective:** Optimize valency and spatial arrangement to maximize tumor-density selectivity and tight immunological synapse formation

## Starting Inputs

- Load TAA ectodomain (with membrane anchor), CD3ε complex, and 1+1 vs. 2+1 structural templates.

## Design Constraints

- Verify that the inner/head-to-tail CD3 arm does not sterically clash with the membrane-bound TAA when bridged.
- Include 1+1 monovalent TAA×CD3 as the matched baseline control.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Synapse span | Predicted inter-membrane distance between T-cell CD3 and tumor TAA anchor (target 13–15 nm) | Measures CD45 exclusion compatibility. |
| Paratope geometry | TAA1–TAA2 bivalent reach (A) and TAA–CD3 bridging angle (deg) | Verifies simultaneous cis-TAA avidity + trans-CD3 engagement. |
| Avidity selectivity | Model-predicted high-density vs. low-density TAA occupancy ratio (2+1 vs. 1+1) | Quantifies on-target/off-tumor margin. |

Source references: Bacac et al. (*Clin Cancer Res* 2016) CEA-TCB 2+1 format; 2022–2025 TCE 2+1 geometry & PBPK studies.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_011_tce_2plus1_format_synapse_geometry_optimization/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_011_tce_2plus1_format_synapse_geometry_optimization/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_011_tce_2plus1_format_synapse_geometry_optimization/<run_id>/` and configuration under `config/tasks/task_011_tce_2plus1_format_synapse_geometry_optimization/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_011_tce_2plus1_format_synapse_geometry_optimization`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_011_tce_2plus1_format_synapse_geometry_optimization/reference.md)
- [Execution records](../../runs/task_011_tce_2plus1_format_synapse_geometry_optimization/)
