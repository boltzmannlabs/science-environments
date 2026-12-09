# Task: task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk

**scFv vs. VHH CAR-T Surface Aggregation and Tonic-Signaling Risk Screening**

## Description

Evaluate and compare scFv and VHH CAR ectodomains for exposed hydrophobic/cationic surface patches, VH–VL interface instability, and oligomerization propensity that drive antigen-independent CAR clustering and tonic signaling.

## Target

**Domain Context:** Antigen-independent CAR tonic signaling & T-cell exhaustion prevention\
**Evaluated Property / Endpoint:** Surface aggregation/patch risk score and tonic-signaling classification (high vs. low tonic)\
**Molecular Format:** scFv (VH–linker–VL) and single-domain VHH ectodomains\
**Primary Reference / Dataset:** Matched scFv vs. VHH CAR panels (e.g., CD123, BCMA, GD2 14g2a high-tonic vs. CD19 FMC63 low-tonic benchmarks)\
**Objective:** Distinguish tonic-signaling-prone binders (e.g., GD2 14g2a scFv) from low-tonic scFv/VHH binders before T-cell transduction

## Starting Inputs

- Load scFv and VHH CAR binder sequences with known high-tonic vs. low-tonic experimental phenotypes.

## Design Constraints

- Model full scFv including the (G4S)3 or Whitlow linker so exposed VH–VL surfaces are captured accurately.
- Include FMC63 (low-tonic reference) and 14g2a (high-tonic reference) as controls.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Tonic risk separation | AUROC separating high-tonic vs. low-tonic CAR binders | Evaluated on curated scFv/VHH panel. |
| Biophysical drivers | Positive patch area (PPC), hydrophobic patch (PSH) and VH–VL interface energy | Reported per construct. |

Source references: Long et al. (*Nat Med* 2015) GD2 14g2a tonic signaling; Barden et al. (*JITC* 2024, doi:10.1136/jitc-2024-010208); matched CD123 VHH vs. scFv CAR benchmarks (2024–2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/reference.md).

## Expected Output

**Format:** `car_binder_bundle`\
**Directory after execution:** `results/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/<run_id>/` and configuration under `config/tasks/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Explicitly note that intracellular costimulatory domains (CD28 vs. 4-1BB) modulate tonic signaling magnitude independently of ectodomain aggregation.

## Repository traceability

- task_id: `task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk`
- Environment: `car_t_binder_design`
- [Benchmark reference](../../benchmark/definitions/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/reference.md)
- [Execution records](../../runs/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/)
