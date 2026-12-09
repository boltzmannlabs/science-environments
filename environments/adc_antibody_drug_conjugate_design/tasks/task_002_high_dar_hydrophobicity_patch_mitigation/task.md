# Task: task_002_high_dar_hydrophobicity_patch_mitigation

**High-DAR (DAR 4 vs. DAR 8) Hydrophobicity and Aggregation Mitigation**

## Description

Model and compare solvent-accessible hydrophobic surface expansion for hydrophobic payloads (e.g., MMAE vs. DXd/exatecan) at DAR 2, 4 and 8, and rank polar/zwitterionic linker-spacer designs that minimize ADC aggregation and RES clearance risk.

## Target

**Domain Context:** Hydrophobic-payload ADC solubility and PK optimization\
**Evaluated Property / Endpoint:** Delta hydrophobic SASA / HIC-retention shift across DAR 2/4/8 and linker polarity variants\
**Molecular Format:** Conjugated IgG1 Fab/Fc + linker-payload constructs\
**Primary Reference / Dataset:** Published DAR-series HIC/aggregation benchmarks (e.g., Lyon et al. *Nat Biotechnol* 2015 PEGylated/hydrophilic linkers; ADCdb DAR records)\
**Objective:** Enable homogeneous DAR 4–8 loading without triggering rapid hepatic/RES clearance

## Starting Inputs

- Load antibody structure, conjugation site coordinates, and SMILES for hydrophobic payloads + standard vs. hydrophilic/PEG-branched linkers.

## Design Constraints

- Compute both payload-only physicochemical descriptors (cLogP, TPSA) and conjugated 3D hydrophobic surface patch area.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Hydrophobicity mitigation | Delta hydrophobic SASA & predicted HIC shift (hydrophilic vs. standard linker) | Evaluated at matched DAR 4 and DAR 8. |
| Aggregation risk | Predicted SEC monomer / self-association risk reduction | Compared against unconjugated mAb control. |

Source references: Lyon et al., *Nat Biotechnol* 33:733 (2015); *ADCdb* (*NAR* 2024).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_002_high_dar_hydrophobicity_patch_mitigation/reference.md).

## Expected Output

**Format:** `adc_design_bundle`\
**Directory after execution:** `results/task_002_high_dar_hydrophobicity_patch_mitigation/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_002_high_dar_hydrophobicity_patch_mitigation/<run_id>/` and configuration under `config/tasks/task_002_high_dar_hydrophobicity_patch_mitigation/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Do not extrapolate DAR=2 stability linearly to DAR=8 without modeling spatial clustering of conjugation sites.

## Repository traceability

- task_id: `task_002_high_dar_hydrophobicity_patch_mitigation`
- Environment: `adc_antibody_drug_conjugate_design`
- [Benchmark reference](../../benchmark/definitions/task_002_high_dar_hydrophobicity_patch_mitigation/reference.md)
- [Execution records](../../runs/task_002_high_dar_hydrophobicity_patch_mitigation/)
