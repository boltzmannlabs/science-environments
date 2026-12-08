# Workflow — run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337

Task: `TASK-004` ([Retro-aldolase catalytic-array scaffolding and dynamics](../../../tasks/TASK-004-riff-diff-retroaldolases/task.md))  
SCI Session: `20261203_105133_70c337` (`denovo_4`)  
Controller Run ID: `e5753b31cdf445f3acf8c1c8e0bb6eff` (`boltzmann_worker_recovery_20261204_v7`)

## Objective and inputs

Scaffold the RA95.5-8F (`5AN7`) retro-aldolase catalytic tetrad (`Tyr A1051`, `Lys A1083`, `Asn A1110`, `Tyr A1180`, ligand `LLK Z5001`), design sequences, predict independent folds, assess sidechain packing/energy/complex geometry/protonation/chemistry, and evaluate against `TASK-004` criteria.

## Performed steps (all 9 frozen controller stages accepted)

| Stage | Purpose | Tools / Source | Status |
| --- | --- | --- | --- |
| prepare | Validate `5AN7` catalytic array, resolve request & evaluation plan | Frozen controller + independent review | Accepted |
| generate | 50-step CPU RFdiffusion (`Base_ckpt`, seed 42, 200 aa) + LigandMPNN (`T=0.1`, seed 42) fixing `A25=N`, `A79=K`, `A135=Y`, `A175=Y` | Local RFdiffusion + LigandMPNN | Accepted (1 candidate) |
| sequence_screen | SignalP 6.0, DeepTMHMM, ProtParam with matched `5AN7` control | Hosted/local screeners | Accepted |
| fold | Independent sequence-only fold (`mean pLDDT 0.90`, `Cα RMSD 1.503 Å` vs generated backbone) + RA95.5-8F positive control | ToolUniverse `ESMFold_predict_structure` | Accepted |
| aggregation | LigandMPNN sidechain repacking + OpenMM `8.3.1` Amber14/GBN2 constrained apo energy (`-121.914` vs `-145.944 kJ/mol/res`) | LigandMPNN + OpenMM 8.3.1 (Rosetta/SAP unavailable) | Accepted (SAP/Rosetta UNRESOLVED) |
| complex | Design-conditioned complex geometry check (`K79 NZ–LLK C13 = 3.397 Å`, 3 hard `A71 CB` clashes `0.83–1.78 Å`) | Geometric audit | Accepted (verified reactive-geometry FAIL) |
| catalytic_states | ProtoSS protonation states for candidate and deposited `5AN7` control (LLK removed by ProtoSS clash filter) | ProtoSS (2-state 20-pred ensembles & 20×20 ns apo MD not run) | Accepted (ensembles/MD UNRESOLVED) |
| chemistry | Gas-phase retro-aldol and hemiaminal surrogate reaction energies (`B3LYP/def2-SVP`, `RHF/STO-3G`) | PySCF (`code/pyscf_reaction_energies.py`) | Accepted (protein-bound barriers UNRESOLVED) |
| evaluate | Consolidate 9-group evaluation (`3 PASS`, `1 FAIL`, `5 UNRESOLVED`, `0 qualified`) | Frozen controller evaluator | Accepted (`PARTIAL`) |

## Configuration and results

- [Run configuration](../../../config/tasks/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337.json)
- [Run metadata](run.json)
- [Input manifest](input_manifest.json)
- [Result report](../../../results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/REPORT.md)
- [Result provenance](../../../results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/provenance.json)
- [Run evaluation](../../../results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/evaluation.json)
