# Result report — TASK-004 / run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337

## Execution identity

- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-004` ([Retro-aldolase catalytic-array scaffolding and dynamics](../../../tasks/TASK-004-riff-diff-retroaldolases/task.md))
- **Run ID:** `run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337`
- **SCI session:** `20261203_105133_70c337` (`denovo_4`)
- **Controller run ID:** `e5753b31cdf445f3acf8c1c8e0bb6eff` (`boltzmann_worker_recovery_20261204_v7`)
- **Execution status:** `partial` (all 9 frozen controller stages executed and independently accepted; 0 qualified candidates due to verified `reactive_geometry` failure and 5 `UNRESOLVED` groups)
- **Scientific outcome:** `Rejected` (`0` qualified candidates; see [`evaluation.json`](evaluation.json))
- **Start / end time (UTC):** `2026-12-03T10:52:38Z` — `2026-12-05T07:21:14Z`

## Configuration

- **Config ID:** `CFG-TASK-004-run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337` (version `1`)
- **Configuration file:** [`config/tasks/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337.json`](../../../config/tasks/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337.json)

## Inputs

Verified inputs and SHA-256 checksums are recorded in [`input_manifest.json`](../../../runs/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/input_manifest.json), including `catalytic_array.pdb` (RA95.5-8F / `5AN7` tetrad + `LLK Z5001`), deposited `5AN7` control, and ESMFold input records.

## Method

Executed all 9 controller stages under independent review: `prepare` → `generate` (RFdiffusion `Base_ckpt` 50 steps + LigandMPNN `T=0.1` seed 42) → `sequence_screen` (SignalP 6.0 / DeepTMHMM / ProtParam + `5AN7` control) → `fold` (ToolUniverse ESMFold sequence-only + RA95.5-8F control) → `aggregation` (LigandMPNN repack + OpenMM 8.3.1 Amber14/GBN2 apo energy) → `complex` (design-conditioned complex geometry check) → `catalytic_states` (ProtoSS protonation) → `chemistry` (PySCF `B3LYP/def2-SVP` and `RHF/STO-3G` gas-phase surrogate energies) → `evaluate`. Rosetta/AttnPacker, 20×20 ns apo MD, 20-prediction two-state ensembles, and Foldseek/TM-align novelty search were not available/executed and remain explicitly `UNRESOLVED`.

## Generated artifacts

| Artifact | Role | Original tool filename |
| --- | --- | --- |
| [`art001_rfdiffusion_20261204T140603Z_70c337_base-ckpt_seed42_t50_len200.pdb`](artifacts/art001_rfdiffusion_20261204T140603Z_70c337_base-ckpt_seed42_t50_len200.pdb) | generated_backbone_structure | `design_42.pdb` |
| [`art002_rfdiffusion_20261204T140603Z_70c337_base-ckpt_seed42_t50_len200.trb`](artifacts/art002_rfdiffusion_20261204T140603Z_70c337_base-ckpt_seed42_t50_len200.trb) | generation_trajectory_metadata | `design_42.trb` |
| [`art003_rfdiffusion_20261204T142522Z_70c337_base-ckpt_seed42_t50_len200_post.pdb`](artifacts/art003_rfdiffusion_20261204T142522Z_70c337_base-ckpt_seed42_t50_len200_post.pdb) | generated_backbone_postprocessed | `design_42_post.pdb` |
| [`art004_ligandmpnn_20261204T142631Z_70c337_ligandmpnn_t0.1_seed42.fa`](artifacts/art004_ligandmpnn_20261204T142631Z_70c337_ligandmpnn_t0.1_seed42.fa) | designed_sequences_raw_fasta | `design_42_post_v1.fa` |
| [`art005_esmfold_20261204T191251Z_70c337_esmfold_design42_seqonly.pdb`](artifacts/art005_esmfold_20261204T191251Z_70c337_esmfold_design42_seqonly.pdb) | independent_predicted_structure_candidate | `assessment_model_candidate.pdb` |
| [`art006_esmfold_20261204T191251Z_70c337_esmfold_control-5an7_seqonly.pdb`](artifacts/art006_esmfold_20261204T191251Z_70c337_esmfold_control-5an7_seqonly.pdb) | independent_predicted_structure_control | `reference_control_esmfold.pdb` |
| [`art007_ligandmpnn_20261204T232131Z_70c337_ligandmpnn_design42_repacked.pdb`](artifacts/art007_ligandmpnn_20261204T232131Z_70c337_ligandmpnn_design42_repacked.pdb) | repacked_assessment_structure | `assessment_model_candidate_packed_1_1.pdb` |
| [`art008_openmm_20261205T010624Z_70c337_amber14-gbn2_design42_apo-min.pdb`](artifacts/art008_openmm_20261205T010624Z_70c337_amber14-gbn2_design42_apo-min.pdb) | apo_minimized_structure_candidate | `candidate_refined.pdb` |
| [`art009_openmm_20261205T011603Z_70c337_amber14-gbn2_control-5an7_apo-min.pdb`](artifacts/art009_openmm_20261205T011603Z_70c337_amber14-gbn2_control-5an7_apo-min.pdb) | apo_minimized_structure_control | `control_refined.pdb` |
| [`art010_complex-transfer_20261205T022306Z_70c337_design-conditioned_design42_llk.pdb`](artifacts/art010_complex-transfer_20261205T022306Z_70c337_design-conditioned_design42_llk.pdb) | design_conditioned_complex_pose | `complex_model_candidate.pdb` |
| [`art011_protoss_20261205T043700Z_70c337_protoss_design42_protonated.pdb`](artifacts/art011_protoss_20261205T043700Z_70c337_protoss_design42_protonated.pdb) | protonated_structure_candidate | `protoss_candidate/protein.pdb` |
| [`art012_protoss_20261205T041021Z_70c337_protoss_control-5an7_protonated.pdb`](artifacts/art012_protoss_20261205T041021Z_70c337_protoss_control-5an7_protonated.pdb) | protonated_structure_control | `protoss_control/protein.pdb` |
| [`art013_pyscf_20261205T060522Z_70c337_b3lyp-def2svp_gas-phase_retroaldol.json`](artifacts/art013_pyscf_20261205T060522Z_70c337_b3lyp-def2svp_gas-phase_retroaldol.json) | gas_phase_reaction_energies | `pyscf_reaction_energies.json` |

## Results

- **Candidate `TASK004_design_42_ligandmpnn_T0.1_seed42` (200 aa):** catalytic tetrad preserved at `A25=N`, `A79=K`, `A135=Y`, `A175=Y`.
- **Fold & integrity (`PASS`):** ESMFold mean pLDDT `0.90` (`197/200 >= 0.70`, `0 < 0.50`), Kabsch Cα RMSD vs generated backbone `1.503 Å`, `0` integrity outliers; `0` signal peptides, `0` TM helices.
- **Constrained apo energy (OpenMM 8.3.1 Amber14/GBN2):** candidate `-121.914 kJ/mol/res` vs matched RA95.5-8F control `-145.944 kJ/mol/res` (not interchangeable with Rosetta energy).
- **Reactive geometry (`FAIL`):** `K79 NZ–LLK C13 = 3.397 Å` (vs `1.27–1.31 Å` covalent range), `3` hard `A71 CB` nonbonded clashes (`0.83–1.78 Å`), loose tetrad Cα constellation (`7.35–16.07 Å`), and `LLK` removed by ProtoSS clash filter.
- **Group summary:** `3 PASS` (`reaction_identity`, `fold_and_physical_integrity`, `assembly_and_interface`), `1 FAIL` (`reactive_geometry`), `5 UNRESOLVED` (`solubility`, `aggregation`, `protonation_and_stabilization`, `states_and_chemical_steps`, `operating_compatibility`).

Machine-readable tables: [`candidates.csv`](candidates.csv) · [`metrics.csv`](metrics.csv) · [`metrics.json`](metrics.json) · [`residue_atom_mapping.csv`](residue_atom_mapping.csv) · [`selection.csv`](selection.csv) · [`shortlist.csv`](shortlist.csv) · [`benchmark_comparison.csv`](benchmark_comparison.csv) · [`sequences.fasta`](sequences.fasta).

## Technical validation

All 9 stages passed independent frozen-controller review with zero unreconciled calls (`active_seconds: 66,658.8`, `cpu_core_hours: 5.083`, `gpu_hours: 0.0`, `$0.00` spend).

## Scientific evaluation

- Candidate achieves high sequence-only fold confidence (`pLDDT 0.90`) and `1.503 Å` design-to-fold Cα agreement, but fails catalytic active-site geometry (`K79 NZ–LLK C13 = 3.397 Å` with 3 hard steric clashes) and lacks Rosetta/SAP, apo MD dynamics, two-state active-site ensembles, and TM-score novelty checks.
- Four-stage evaluation ([`evaluation.json`](evaluation.json)): `hypothesis_generation` = Pass (`1`, `8.5`), `workflow_planning` = Pass (`1`, `8.5`), `workflow_execution` = Pass (`1`, `8.0`), `outcome` = Fail/Rejected (`0`, `3.5`).

## Limitations

- Single-candidate pilot (`1` generated sequence) without multi-backbone iterative refinement.
- Licensed Rosetta/AttnPacker unavailable; SAP, Rosetta energy, 20×20 ns apo MD, 20-prediction Michaelis/hemiaminal ensembles, protein-bound barriers, and PDB TM-score remain `UNRESOLVED`.

## Reproducibility

- [Run configuration](../../../config/tasks/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337.json)
- [Run metadata](../../../runs/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/run.json)
- [Workflow documentation](../../../runs/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/workflow.md)
- [Input manifest](../../../runs/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/input_manifest.json)
- [Artifact provenance](provenance.json)
- [Four-stage evaluation record](evaluation.json)
- [Benchmark comparison](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
