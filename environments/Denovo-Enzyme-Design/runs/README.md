# Runs

Execution records are organized as `runs/<task-id>/<run-id>/`. Each run must identify its task explicitly and link to its configuration and result directory when a result exists.

Currently retained:

- [`TASK-001/RUN-HISTORICAL-001/`](TASK-001/RUN-HISTORICAL-001/) — historical RFdiffusion2 retroaldolase record (`GLP1_p03_variable_s02`).
- [`TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/`](TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/) — `Denovo_2` cysteine hydrolase execution (RFdiffusion2 + LigandMPNN + Boltzmann fold + PLACER 50+50 ensembles; status `partial`).
- [`TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/`](TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/) — `denovo_3` serine hydrolase execution (RFdiffusion3 + LigandMPNN cycle 1 + Boltzmann `Enzymes`; status `partial`, stopped in `sequence_screen` review by HTTP 429).
- [`TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/`](TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/) — `denovo_4` Riff-Diff retroaldolase execution (all 9 controller stages accepted: RFdiffusion + LigandMPNN + ESMFold + OpenMM + ProtoSS + PySCF; status `partial`).
- [`TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/`](TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/) — `denovo_5` Riff-Diff MBHase execution (separate Array A and Array B 50-step RFdiffusion scaffolds; status `partial`, awaiting sequence design).
- [`TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/`](TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/) — `denovo_6` Kemp eliminase calculation-only assessment (`Des27`/`Des27.7`; OpenMM GPU `npt100` equilibration + Q6 4-rank benchmark; status `partial`, `paused_budget_limit`).
- [`TASK-007/run_20261203T105711Z/`](TASK-007/run_20261203T105711Z/) — Kemp elimination reaction-surface assessment (`KE07`/`KE10(V131N)`/`KE15`/`KE16` + aqueous_acetate; reconstructed PDDG-PM3 QM/MM; status `partial`, sampling in progress; no activation free energy).
- [`TASK-008/run_001_ame_motif_scaffold/`](TASK-008/run_001_ame_motif_scaffold/) — AME apo-motif scaffolding (`partial`).
- [`TASK-009/run_20261221T120608Z/`](TASK-009/run_20261221T120608Z/) — MotifBench-30 scaffolding (`partial`).
- [`TASK-010/run_20261218T0637Z/`](TASK-010/run_20261218T0637Z/) — ESM3 PETase scaffolding (`partial`).
- [`TASK-011/run_001/`](TASK-011/run_001/) — PLACER 5AN7 ensemble preorganization (`partial`).
- [`TASK-012/run_20261218_enzycontrol/`](TASK-012/run_20261218_enzycontrol/) — EnzyControl / Genzyme_Generation backbone run (`partial`).
- [`TASK-013/run_001_nac_lef_md_20261218T065000Z/`](TASK-013/run_001_nac_lef_md_20261218T065000Z/) — NAC/LEF MD screening (`partial`).
- [`TASK-014/run_20261218T090000Z/`](TASK-014/run_20261218T090000Z/) — EnerZyme SAM MTase barrier (`partial`).
- [`TASK-015/run_001/`](TASK-015/run_001/) — MAPLE Diels-Alderase TS (`partial`).
- [`TASK-016/run_20261218T000000Z/`](TASK-016/run_20261218T000000Z/) — Zn metallohydrolase design (`partial`).
- [`TASK-017/run_20261218T071000Z/`](TASK-017/run_20261218T071000Z/) — Cofactor-free luciferase NTF2 prep (`partial`).
