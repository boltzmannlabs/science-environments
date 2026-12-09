# Task: task_006_hic_hydrophobicity_and_surface_patch_optimization

**HIC Hydrophobicity Prediction and Surface Patch Repair**

## Description

Predict Hydrophobic Interaction Chromatography (HIC) retention time and design minimal framework/CDR-adjacent substitutions that reduce hydrophobic surface patches while preserving paratope geometry.

## Target

**Target:** Human PCSK9 / High-HIC Clinical mAbs (GDPa1 & Jain 2017 HIC panels; patch-repair parent: Bococizumab, [PDB 3SQO](https://www.rcsb.org/structure/3SQO) / clinical high-HIC mAbs)\
**Evaluated Property / Endpoint:** HIC retention time (min) and 3D hydrophobic patch area (PSH / SAP)\
**Reference Dataset:** GDPa1 HIC + Jain 2017 HIC clinical panels + OPIG TAP\
**Antibody Format:** Paired VH/VL Fv / Fab\
**Objective:** Predict HIC retention and design <=4 non-paratope substitutions reducing hydrophobic patches

## Starting Inputs

- Load HIC benchmark sequences and high-HIC parent mAb structures with declared editable non-paratope masks.

## Design Constraints

- Do not mutate declared antigen-contacting paratope residues in the repair sub-task.
- Limit edits to <=4 substitutions per variant and verify stability preservation.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| HIC prediction | Signed Spearman rho against experimental HIC retention time | Evaluated on GDPa1/Jain splits. |
| Patch repair | Delta PSH/SAP reduction and structural CDR RMSD (<1.0 A) | Compared to unchanged parent control. |

Source references: GDPa1/AbDev (*mAbs* 2026); Jain et al. (*PNAS* 2017); Raybould et al. TAP (*PNAS* 2019).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_006_hic_hydrophobicity_and_surface_patch_optimization/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_006_hic_hydrophobicity_and_surface_patch_optimization/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_006_hic_hydrophobicity_and_surface_patch_optimization/<run_id>/` and configuration under `config/tasks/task_006_hic_hydrophobicity_and_surface_patch_optimization/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Clearly separate predictive ranking (fixed panel) from mutational patch repair (generative).

## Repository traceability

- task_id: `task_006_hic_hydrophobicity_and_surface_patch_optimization`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_006_hic_hydrophobicity_and_surface_patch_optimization/reference.md)
- [Execution records](../../runs/task_006_hic_hydrophobicity_and_surface_patch_optimization/)
