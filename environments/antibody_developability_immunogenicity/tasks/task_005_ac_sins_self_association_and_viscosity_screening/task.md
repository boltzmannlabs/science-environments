# Task: task_005_ac_sins_self_association_and_viscosity_screening

**AC-SINS Self-Association and High-Concentration Viscosity Screening**

## Description

Predict antibody self-association (AC-SINS plasmon wavelength shift) and high-concentration viscosity liability (>150 mg/mL) using 3D electrostatic dipole, charge asymmetry, and hydrophobic patch features.

## Target

**Target:** Subcutaneous High-Concentration Clinical mAbs (Jain 2017 & GDPa1 AC-SINS + Sharma 2014 viscosity panel, e.g., omalizumab / clinical IgG1s at 150 mg/mL)\
**Evaluated Property / Endpoint:** AC-SINS delta-lambda-max (nm) and viscosity (cP at 150 mg/mL)\
**Reference Dataset:** Jain 2017 AC-SINS, GDPa1 AC-SINS, Sharma et al. (*PNAS* 2014) clinical viscosity panel\
**Antibody Format:** Paired VH/VL Fv and full-length IgG1\
**Objective:** Screen self-association and high-viscosity liabilities prior to subcutaneous formulation

## Starting Inputs

- Load paired VH/VL sequences, buffer pH (typically pH 6.0–7.4), and experimental AC-SINS / viscosity labels.

## Design Constraints

- Compute pH-aware protonation states matching the declared formulation/assay pH.
- Report AC-SINS and viscosity metrics separately.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| AC-SINS ranking | Signed Spearman rho and high-risk AUROC (>11 nm) | Matched buffer pH condition. |
| Viscosity triage | AUROC for high viscosity (>20 cP at 150 mg/mL) | Evaluated on clinical viscosity panel. |

Source references: Jain et al. (*PNAS* 2017); GDPa1/AbDev (*mAbs* 2026); Sharma et al. (*PNAS* 2014) Fv charge/viscosity rules.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_005_ac_sins_self_association_and_viscosity_screening/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_005_ac_sins_self_association_and_viscosity_screening/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_005_ac_sins_self_association_and_viscosity_screening/<run_id>/` and configuration under `config/tasks/task_005_ac_sins_self_association_and_viscosity_screening/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Include Fv net charge, VH–VL charge asymmetry (SFvCSP), dipole moment and hydrophobic patch baselines.

## Repository traceability

- task_id: `task_005_ac_sins_self_association_and_viscosity_screening`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_005_ac_sins_self_association_and_viscosity_screening/reference.md)
- [Execution records](../../runs/task_005_ac_sins_self_association_and_viscosity_screening/)
