# Benchmark: W1-Humira pH-dependent conformational landscape

**Task ID:** `TASK-001`

**Task:** [TASK-001 antibody pH-dependent conformational landscape](../../../tasks/TASK-001-antibody-ph-dependent-conformational-landscape/task.md)

## Published results

**Source:** Hong et al., Biomolecules 2021, 11(2):334. DOI 10.3390/biom11020334; PMCID PMC7926962.

- 200-ns CpHMD analysis of W1-Humira reports HCDR3-LCDR3 loop-center separations of approximately 15 A at pH 6.0 and approximately 12 A at pH 7.4 (Figure 4; text values, approximate).
- GaMD/CpHMD 2D PMF analysis identified pH-dependent low-PMF conformational states (Tables 1-2; PMF values in kcal/mol).
- In vitro ELISA reported near-zero W1 binding signal at pH 6.0 and detectable binding at pH 7.4 (Figure 6).

## Evaluation criteria

| Criterion | Comparison requirement | Acceptance boundary |
| --- | --- | --- |
| Conformational observables | Same loop definitions, atom selections and alignment as the publication; production-equilibrium sampling at 310 K | Restrained preparation means are non-comparable staging diagnostics |
| PMF | Bias-reweighted production ensembles with reweighting support counts | Native histograms from biased or preparation trajectories are non-comparable |
| Binding endpoints | Experimental assay values; not computable from Fab-only simulations | Static pKa/charge predictions cannot validate binding affinity |

Post-hoc comparison records live under `benchmark/evaluation/TASK-001/comparisons/`.
