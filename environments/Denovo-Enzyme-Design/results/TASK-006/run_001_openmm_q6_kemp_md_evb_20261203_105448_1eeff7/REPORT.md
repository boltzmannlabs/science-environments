# Result report — TASK-006 / run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7

## Execution identity

- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-006` ([Kemp eliminase substrate retention and reaction profiles](../../../tasks/TASK-006-kemp-eliminases/task.md))
- **Run ID:** `run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7`
- **SCI session:** `20261203_105448_1eeff7` (`denovo_6`, monitor cron `d3bdaaa2d0f0`)
- **Task type:** Calculation-only assessment of existing designs `Des27` and `Des27.7`
- **Execution status:** `partial` (solvated OpenMM systems prepared, 1,564 checkpointed GPU invocations reached the 49 GPU-h budget ceiling still inside `npt100` equilibration with `0` production MD steps; Q6 `Qdyn6p` 500-step 4-rank MPI benchmark ran with `0/120` EVB trajectories)
- **Scientific outcome:** `Rejected` (all target production MD and EVB endpoints `unavailable` up to 49 GPU-h pause point; see [`evaluation.json`](evaluation.json))
- **Start / end time (UTC):** `2026-12-03T10:55:41Z` — `2026-12-06T07:32:21Z`

## Configuration

- **Config ID:** `CFG-TASK-006-run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7` (version `1`)
- **Configuration file:** [`config/tasks/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7.json`](../../../config/tasks/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7.json)

## Inputs

All 8 starting structures (`Des27` and `Des27.7` liganded/unliganded and IN/OUT orientations), Asp162 reactive atom mappings, and classical preparation metadata are checksummed in [`input_manifest.json`](../../../runs/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/input_manifest.json).

## Method

1. Verified all 8 starting structures, sequences, and Asp162 / 5-nitrobenzisoxazole reactive atom mappings; built solvated OpenMM systems (`37,805–38,095` atoms) and compiled `Q6/Qdyn6p` from source.
2. Executed capacity-gated, checkpointed GPU OpenMM equilibration across 20 replicas (`worker_v5`, 1,564 invocations, cumulative ceiling 49 GPU-hours, `$0.00` spend) and ran a 500-step 4-rank MPI `Qdyn6p` throughput benchmark (`17.8 s`, ~29 steps/s).
3. Did **not** shorten the declared sampling targets (`20 × 1 µs` classical MD and `120 × EVB` trajectories) or fabricate metrics when local throughput proved infeasible within the authorized 49 GPU-h / 112 CPU-core-h ceilings.

## Generated artifacts

| Artifact | Role | Original tool filename |
| --- | --- | --- |
| [`art001_openmm_20261206T072043Z_1eeff7_openmm-gpu_npt100-progress_20replicas.json`](artifacts/art001_openmm_20261206T072043Z_1eeff7_openmm-gpu_npt100-progress_20replicas.json) | classical_md_equilibration_progress_summary | `worker_v5/state.json (per-replica summary)` |
| [`art002_q6-qdyn6p_20261204T041519Z_1eeff7_q6-mpi4_steps500_dt1fs_benchmark.json`](artifacts/art002_q6-qdyn6p_20261204T041519Z_1eeff7_q6-mpi4_steps500_dt1fs_benchmark.json) | evb_throughput_benchmark_receipt | `q6_parallel_benchmark/receipt.json` |

## Results

- **Classical MD (`20 × 1 µs` target):** `0` production steps completed. Five replicas reached `707,000–770,000` `npt100` equilibration steps (`Des27.7_liganded r1`, `Des27.7_unliganded r2/r5`, `Des27_liganded r5`, `Des27_unliganded r3`); 15 replicas recorded transport/validation failures at `9,000` steps.
- **EVB (`120` trajectories target):** `0/120` completed. 4-rank MPI `Qdyn6p` startup benchmark completed 500 steps in `17.80 s` (`exit_code: 0`), indicating ~180,000 CPU core-hours would be needed for the full 4,824-ns EVB campaign.
- **Scientific endpoints:** Substrate-bound occupancy, reactive fraction, conditional IN/OUT occupancies, and EVB IN/OUT ΔG‡ for `Des27` and `Des27.7` all remain **`unavailable`**.

Machine-readable tables: [`candidates.csv`](candidates.csv) · [`metrics.csv`](metrics.csv) · [`metrics.json`](metrics.json) · [`residue_atom_mapping.csv`](residue_atom_mapping.csv) · [`selection.csv`](selection.csv) · [`shortlist.csv`](shortlist.csv) · [`benchmark_comparison.csv`](benchmark_comparison.csv) · [`sequences.fasta`](sequences.fasta).

## Technical validation

- Solvated minimization and 1,564 checkpointed invocations were tracked under frozen plan `pipeline_plan_v5.json` with zero silent retries and honest `paused_budget_limit` termination.
- Q6 `Qdyn6p` binary checksum (`81bfc05841...`) and normal 500-step termination verified.

## Scientific evaluation

- Cannot compare against Listov et al. (*Nature* 2025, Supplementary Tables 2–3: Des27 `37%` bound / `9%` reactive / `11%` IN / `66%` OUT / ΔG‡ `16.6 ± 2.1` IN & `17.1 ± 2.4` OUT kcal/mol; Des27.7 `88%` / `21%` / `24%` / `57%` / `13.2 ± 0.6` & `15.5 ± 1.5` kcal/mol) because zero production MD nanoseconds and zero EVB reaction profiles completed.
- Four-stage evaluation ([`evaluation.json`](evaluation.json), scored on execution completed up to budget pause): `hypothesis_generation` = Pass (`1`, `8.5`), `workflow_planning` = Pass (`1`, `8.5`), `workflow_execution` = Fail (`0`, `4.5`), `outcome` = Fail/Rejected (`0`, `1.0`).

## Limitations

- Single-workstation compute capacity (~500–8,100 GPU-h needed for `20 × 1 µs` classical MD; ~180,000 CPU core-h for full Q6 EVB) prevented reaching production sampling within the authorized 49 GPU-h / 112 CPU core-h budget.

## Reproducibility

- [Run configuration](../../../config/tasks/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7.json)
- [Run metadata](../../../runs/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/run.json)
- [Workflow documentation](../../../runs/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/workflow.md)
- [Input manifest](../../../runs/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/input_manifest.json)
- [Artifact provenance](provenance.json)
- [Four-stage evaluation record](evaluation.json)
- [Benchmark comparison](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_reference.md)
