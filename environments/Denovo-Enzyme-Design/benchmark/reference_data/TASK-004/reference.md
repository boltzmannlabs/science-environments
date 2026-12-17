# Benchmark: retro-aldolase catalytic-array scaffolding and dynamics

Task ID: `TASK-004`  
Benchmark definition: [`benchmark/definitions/TASK-004.md`](../../definitions/TASK-004.md)

## Published Results

Source: [Braun et al., *Computational enzyme design by catalytic motif scaffolding*, Nature 649, 237–245 (2026)](https://doi.org/10.1038/s41586-025-09747-9), Figure 4c,d and Supplementary Figure 1.

| Published quantity | Value / Outcome | Scope |
| --- | --- | --- |
| AlphaFold2 pLDDT | All 36 selected sequences assigned high confidence | SI Fig. 1 (exact numerical cutoff not tabulated) |
| Catalytic-sidechain RMSD | Cohort average `< 1 Å` | SI Fig. 1 selected RAD models |
| Maximum PDB TM-score | Mean `0.49` across 36 sequences (12 backbones) | Main text (Foldseek + TM-align) |
| SAP/residue, Rosetta energy/residue, apo MD RMSF, two-state active-site metric | Plotted distributions (Fig. 4c,d & SI Fig. 1) | Underlying numerical values not tabulated in caption |

## Saved workflow results

- [Agent Scientist vs reference comparison](../../evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
- [Result report](../../../results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/REPORT.md)
- [Four-stage evaluation record](../../../results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/evaluation.json)
