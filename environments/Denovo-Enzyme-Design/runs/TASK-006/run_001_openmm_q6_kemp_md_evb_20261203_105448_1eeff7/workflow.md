# Workflow — run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7

Task: `TASK-006` ([Kemp eliminase substrate retention and reaction profiles](../../../tasks/TASK-006-kemp-eliminases/task.md))  
SCI Session: `20261203_105448_1eeff7` (`denovo_6`)

## Objective and inputs

Calculation-only assessment of existing Kemp eliminases **Des27** and **Des27.7**: 5 × 1 µs classical MD replicas per bound/unbound system (20 µs total) to measure substrate occupancy and conditional IN/OUT reactive-orientation fractions, plus 30 independent EVB trajectories per enzyme and IN/OUT orientation (120 trajectories total) to compute ΔG‡.

## Performed steps

| Stage | Purpose | Tools / Source | Status |
| --- | --- | --- | --- |
| S0_audit_and_prep | Verify all 8 starting structures, sequences, Asp162/5-nitrobenzisoxazole atom maps; retrieve Zenodo source archive; prepare solvated OpenMM systems (`37,805–38,095` atoms) and compile `Q6/Qdyn6p` | `code/prepare_solvated.py`, OpenMM, `Q6` | Completed |
| S1_minimization | Energy-minimize solvated classical systems (`min_Des27_unliganded`, `min_Des27.7_liganded`, `min_Des27.7_unliganded`) | OpenMM (`code/openmm_classical.py`) | Completed (3/4 recorded in completed_job_ids; all 20 replicas entered MD) |
| S2_classical_md | Capacity-gated checkpointed GPU OpenMM dynamics across 20 replicas (`worker_v5`, 1,564 invocations) | OpenMM GPU (`code/pipeline_worker.py`) | Paused at 49 GPU-h ceiling inside `npt100` equilibration (`0` production steps; 5 replicas at `707k–770k` `npt100` steps, 15 failed at `9k` steps) |
| S3_evb_benchmark | 500-step 4-rank MPI `Qdyn6p` startup throughput check (`17.8 s`, ~29 steps/s → ~180,000 CPU core-h for full 4,824-ns EVB workload) | Local `Q6/Qdyn6p` (`mpirun -np 4`) | Diagnostic benchmark only (`0/120` EVB production trajectories) |
| S4_trajectory_and_evb_analysis | Substrate retention, reactive fraction, conditional IN/OUT occupancy, and EVB ΔG‡ profiles | Not run | Not run (`unavailable`) |

## Configuration and results

- [Run configuration](../../../config/tasks/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7.json)
- [Run metadata](run.json)
- [Input manifest](input_manifest.json)
- [Result report](../../../results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/REPORT.md)
- [Result provenance](../../../results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/provenance.json)
- [Run evaluation](../../../results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/evaluation.json)
