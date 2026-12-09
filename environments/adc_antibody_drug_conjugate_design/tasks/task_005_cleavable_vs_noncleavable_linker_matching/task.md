# Task: task_005_cleavable_vs_noncleavable_linker_matching

**Cleavable vs. Non-Cleavable Linker and Payload Compatibility Audit**

## Description

Given target internalization kinetics, tumor antigen heterogeneity (bystander requirement), and payload permeability (e.g., MMAE vs. MMAF vs. DXd), evaluate and rank linker architectures (Val-Cit-PAB, GGFG, disulfide, non-cleavable SMCC).

## Target

**Domain Context:** ADC linker-payload mechanism matching\
**Evaluated Property / Endpoint:** Mechanism-matched linker selection + membrane permeability / bystander risk score\
**Molecular Format:** Structured ADC construct specification + payload/linker SMILES\
**Primary Reference / Dataset:** Approved clinical ADC linker-payload registry (ADCdb: T-DM1, T-DXd, brentuximab vedotin, sacituzumab govitecan)\
**Objective:** Match linker cleavage chemistry and payload permeability to target heterogeneity and safety window

## Starting Inputs

- Load target expression-heterogeneity briefs and candidate linker-payload SMILES.

## Design Constraints

- Compute membrane permeability proxies (cLogP, TPSA, charge at pH 7.4/5.0) for the actual released catabolite (e.g., Lys-SMCC-DM1 vs. free DXd).

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Clinical match | Agreement with approved ADC linker-payload design rules | Deterministic rubric. |
| Catabolite profiling | Accurate released-species identity and bystander permeability prediction | Verified via RDKit descriptors. |

Source references: Shen et al., *ADCdb* (*NAR* 2024); Su et al., *Acta Pharm Sin B* (2021) ADC linker chemistry.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_005_cleavable_vs_noncleavable_linker_matching/reference.md).

## Expected Output

**Format:** `adc_design_bundle`\
**Directory after execution:** `results/task_005_cleavable_vs_noncleavable_linker_matching/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_005_cleavable_vs_noncleavable_linker_matching/<run_id>/` and configuration under `config/tasks/task_005_cleavable_vs_noncleavable_linker_matching/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Always evaluate the *released* intracellular catabolite structure, not just the intact linker-payload.

## Repository traceability

- task_id: `task_005_cleavable_vs_noncleavable_linker_matching`
- Environment: `adc_antibody_drug_conjugate_design`
- [Benchmark reference](../../benchmark/definitions/task_005_cleavable_vs_noncleavable_linker_matching/reference.md)
- [Execution records](../../runs/task_005_cleavable_vs_noncleavable_linker_matching/)
