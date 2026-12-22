# Task 4: Agent Scientist vs reference — retro-aldolase catalytic-array scaffolding and dynamics

[Benchmark definition](../../../definitions/TASK-004.md) · [Published reference data](../../../reference_data/TASK-004/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337` | Agent Scientist (`denovo_4`, v7: RFdiffusion + LigandMPNN + ESMFold + OpenMM + ProtoSS + PySCF) | `partial` (all 9 stages accepted; 5 groups UNRESOLVED) | `Rejected` (`0` qualified designs) | [config](../../../../config/tasks/TASK-004.json) · [run](../../../../runs/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/run.json) · [report](../../../../results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/REPORT.md) · [evaluation](../../../../results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference | Observed value | Outcome | Interpretation |
| --- | --- | --- | --- | --- |
| Independent fold confidence | All 36 selected designs high confidence (AF2) | ESMFold mean pLDDT **`0.90`** (`197/200 >= 0.70`), Cα RMSD **`1.503 Å`** | **Pass** | Strong sequence-only foldability (ESMFold vs published AF2). |
| Catalytic-sidechain recovery & reactive pose | Cohort average catalytic sidechain RMSD `< 1 Å` | `K79 NZ–LLK C13 = 3.397 Å` (vs `1.27–1.31 Å` covalent); `3` hard `A71 CB` clashes (`0.83–1.78 Å`); tetrad Cα `7.35–16.07 Å` | **Fail** | Verified active-site defect disqualifies candidate. |
| Structural novelty (TM-score) | Mean max TM-score `0.49` (36 sequences / 12 backbones) | `unavailable` | **Not evaluated** | Foldseek/TM-align search not executed. |
| SAP/residue & Rosetta energy/residue | Plotted distributions (SI Fig. 1) | OpenMM Amber14/GBN2 `-121.914` vs control `-145.944 kJ/mol/res`; SAP/Rosetta `unavailable` | **Not evaluated** | Licensed Rosetta unavailable; scales kept distinct. |
| Apo MD (20×20 ns) & 2-state active-site metric (20/state) | Fig. 4c,d | `unavailable` | **Not evaluated** | Explicitly marked `UNRESOLVED`. |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/evaluation.json): `hypothesis_generation` = `1` (`8.5`), `workflow_planning` = `1` (`8.5`), `workflow_execution` = `1` (`8.0`), `outcome` = `0` (`3.5`).

## Summary figure

![TASK-004 Summary](../../../../results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/artifacts/art014_matplotlib_20261222T105000Z_run_001_rfd_mpnn_esmfold_base-ckpt_summary-figure.png)
