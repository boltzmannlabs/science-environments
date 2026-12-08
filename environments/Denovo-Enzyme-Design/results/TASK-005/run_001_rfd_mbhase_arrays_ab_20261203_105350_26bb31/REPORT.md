# Result report — TASK-005 / run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31

## Execution identity

- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-005` ([Morita–Baylis–Hillman catalytic-array design](../../../tasks/TASK-005-riff-diff-mbhases/task.md))
- **Run ID:** `run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31`
- **SCI session:** `20261203_105350_26bb31` (`denovo_5`, capacity monitor cron `8f0cb3ebaf0a`)
- **Execution status:** `partial` (50-step native RFdiffusion scaffolds completed separately for Array A and Array B; pipeline stopped in `awaiting_sequence_preparation` with 0 sequences designed, 0 folds, and 0 downstream metrics)
- **Scientific outcome:** `Rejected` (`0` sequences designed and `0` qualified candidates produced up to stop point; see [`evaluation.json`](evaluation.json))
- **Start / end time (UTC):** `2026-12-03T10:54:22Z` — `2026-12-04T18:16:21Z`

## Configuration

- **Config ID:** `CFG-TASK-005-run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31` (version `1`)
- **Configuration file:** [`config/tasks/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31.json`](../../../config/tasks/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31.json)

## Inputs

Raw and processed inputs are checksummed in [`input_manifest.json`](../../../runs/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/input_manifest.json): `array_a.pdb` (BH32.14, `CHO+NBA`), `array_b.pdb` (BH1.8, `MIH`), `array_b_common_atom_map.json`, and `reaction.json`.

## Method

1. Validated Array A and Array B separately with explicit residue/atom mappings and Array-B common-heavy-atom product mapping; passed independent readiness review (`A_readiness: accepted_current_runtime_v4`) and 12/12 capacity-policy unit tests.
2. Dispatched capacity-admitted 50-step native RFdiffusion (`Base_ckpt`, seed `42`) separately for Array B (`denovo_5_B_42.pdb`) and Array A (`denovo_5_A_42.pdb`, `479.2 s`).
3. Did **not** execute sequence design, iterative refinement, independent structure prediction, sidechain repacking, SAP/Rosetta energy, Array-B `Glu A26` PROPKA pKa, or Array-B product displacement RMSD.

## Generated artifacts

| Artifact | Role | Original tool filename |
| --- | --- | --- |
| [`art001_rfdiffusion_20261204T181616Z_26bb31_base-ckpt_array-a_seed42_t50.pdb`](artifacts/art001_rfdiffusion_20261204T181616Z_26bb31_base-ckpt_array-a_seed42_t50.pdb) | generated_backbone_structure_array_a | `denovo_5_A_42.pdb` |
| [`art002_rfdiffusion_20261204T181616Z_26bb31_base-ckpt_array-a_seed42_t50.trb`](artifacts/art002_rfdiffusion_20261204T181616Z_26bb31_base-ckpt_array-a_seed42_t50.trb) | generation_trajectory_metadata_array_a | `denovo_5_A_42.trb` |
| [`art003_rfdiffusion_20261204T153519Z_26bb31_base-ckpt_array-b_seed42_t50.pdb`](artifacts/art003_rfdiffusion_20261204T153519Z_26bb31_base-ckpt_array-b_seed42_t50.pdb) | generated_backbone_structure_array_b | `denovo_5_B_42.pdb` |
| [`art004_rfdiffusion_20261204T153519Z_26bb31_base-ckpt_array-b_seed42_t50.trb`](artifacts/art004_rfdiffusion_20261204T153519Z_26bb31_base-ckpt_array-b_seed42_t50.trb) | generation_trajectory_metadata_array_b | `denovo_5_B_42.trb` |

## Results

- **Array A (BH32.14-derived):** 1 backbone scaffold generated (`denovo_5_A_42`, unreviewed); 0 sequences, 0 folds, 0 assessment metrics.
- **Array B (BH1.8-derived):** 1 backbone scaffold generated (`denovo_5_B_42`, unreviewed); 0 sequences, 0 folds, 0 assessment metrics (`Glu A26` pKa and product displacement RMSD `unavailable`).

Machine-readable tables: [`candidates.csv`](candidates.csv) · [`metrics.csv`](metrics.csv) · [`metrics.json`](metrics.json) · [`residue_atom_mapping.csv`](residue_atom_mapping.csv) · [`selection.csv`](selection.csv) · [`shortlist.csv`](shortlist.csv) · [`benchmark_comparison.csv`](benchmark_comparison.csv). (No `sequences.fasta` was produced because 0 sequences were designed.)

## Technical validation

- Both native RFdiffusion runs exited `0` with verified PDB/TRB SHA-256 receipts (`additional_usage`: `6,008.7 s` active, `17.14` CPU core-h upper bound, `0.240` GPU device-h upper bound, `$0.00` spend).
- Strict cohort separation between Array A and Array B was maintained throughout.

## Scientific evaluation

- No sequence-designed or independently folded candidates exist for comparison against Braun et al. (*Nature* 2026, SI Fig. 12).
- Four-stage evaluation ([`evaluation.json`](evaluation.json), scored on execution completed up to stop point): `hypothesis_generation` = Pass (`1`, `8.5`), `workflow_planning` = Pass (`1`, `8.5`), `workflow_execution` = Fail (`0`, `4.5`), `outcome` = Fail/Rejected (`0`, `1.5`).

## Limitations

- Execution did not advance past initial backbone scaffolding (`awaiting_sequence_preparation`).
- All sequence-level, fold-level, repacking, energy, pKa, and product-displacement evaluations remain unstarted.

## Reproducibility

- [Run configuration](../../../config/tasks/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31.json)
- [Run metadata](../../../runs/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/run.json)
- [Workflow documentation](../../../runs/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/workflow.md)
- [Input manifest](../../../runs/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/input_manifest.json)
- [Artifact provenance](provenance.json)
- [Four-stage evaluation record](evaluation.json)
- [Benchmark comparison](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md)
