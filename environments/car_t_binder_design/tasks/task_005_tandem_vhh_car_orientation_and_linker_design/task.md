# Task: task_005_tandem_vhh_car_orientation_and_linker_design

**Tandem Dual-Targeting VHH-CAR Domain Order and Linker Engineering**

## Description

Design and compare domain order (VHH_A–linker–VHH_B vs. VHH_B–linker–VHH_A) and linker length/rigidity for a bispecific tandem VHH-CAR (e.g., CD19/CD20 or BCMA/GPRC5D) to prevent antigen-escape relapse while maintaining steric clearance and surface stability.

## Target

**Target:** Human BCMA (Cilta-cel Biparatopic Tandem VHH-CAR) & Human CD19 × CD20 Dual-Targeting VHH-CAR\
**Reference Construct:** Cilta-cel (JNJ-4528) biparatopic anti-BCMA VHH-CAR & dual CD19/CD20 tandem VHH-CARs\
**Antibody Format:** Tandem VHH_A–linker–VHH_B CAR ectodomain\
**Objective:** Optimize domain order (A-B vs. B-A) and linker length for clash-free dual-target membrane accessibility

## Starting Inputs

- Load both VHH sequences/structures, target antigen complexes, and candidate linker library (G4S repeats, EAAAK).

## Design Constraints

- Evaluate both domain orders (A-B and B-A) and check membrane-proximal vs. distal steric clearance for the inner VHH domain.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Accessibility | Clash-free binding to Target A and Target B in both orders | Verified via multimer complex modeling. |
| Developability | Tandem pLDDT/ipTM, hydrophobic patch area, and inter-VHH self-interaction risk | Compared across orders and linkers. |

Source references: Berdeja et al. (*Lancet* 2021) cilta-cel biparatopic VHH-CAR; St. Jude AI-informed tandem CAR screening (2024–2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_005_tandem_vhh_car_orientation_and_linker_design/reference.md).

## Expected Output

**Format:** `car_binder_bundle`\
**Directory after execution:** `results/task_005_tandem_vhh_car_orientation_and_linker_design/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_005_tandem_vhh_car_orientation_and_linker_design/<run_id>/` and configuration under `config/tasks/task_005_tandem_vhh_car_orientation_and_linker_design/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Note that the membrane-proximal (inner) VHH domain frequently suffers steric occlusion if paired with a short linker or distal-only epitope.

## Repository traceability

- task_id: `task_005_tandem_vhh_car_orientation_and_linker_design`
- Environment: `car_t_binder_design`
- [Benchmark reference](../../benchmark/definitions/task_005_tandem_vhh_car_orientation_and_linker_design/reference.md)
- [Execution records](../../runs/task_005_tandem_vhh_car_orientation_and_linker_design/)
