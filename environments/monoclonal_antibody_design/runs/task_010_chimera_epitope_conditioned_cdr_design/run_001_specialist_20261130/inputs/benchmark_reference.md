# Benchmark: IL-1β / Canakinumab: Epitope-Conditioned CDR-H3 Reconstruction

**Task ID:** `task_010_chimera_epitope_conditioned_cdr_design`

**Task:** [IL-1β / Canakinumab: Epitope-Conditioned CDR-H3 Reconstruction](../../../tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md)

## Target and Published Comparison Scope

**Task case:** Human IL-1β–canakinumab, PDB 4G6J, CHIMERA entry `4g6j_H_L_A`.

**Published population:** CDR-H3 co-design on the complete CHIMERA epitope-group test split. The numbers below are population averages, not individual 4G6J scores.

## Paper-Reported Computational Results

**Source:** [CHIMERA-Bench, arXiv v3, Table 3](https://arxiv.org/html/2603.13431v3#S5.T3); metric definitions in Section 4.2 and Appendix A.2.

| Method | AAR ↑ | CAAR ↑ | Cα RMSD (Å) ↓ | Fnat ↑ | DockQ ↑ | Epitope F1 ↑ |
| --- | --- | --- | --- | --- | --- | --- |
| MEAN | 0.42 ± 0.15 | 0.21 ± 0.23 | 2.01 ± 0.89 | 0.48 ± 0.31 | 0.63 ± 0.21 | 0.67 ± 0.29 |
| RAAD | 0.38 ± 0.13 | 0.21 ± 0.23 | 1.95 ± 0.87 | 0.49 ± 0.30 | 0.64 ± 0.21 | 0.67 ± 0.27 |

Values retain the paper's mean ± standard deviation and precision.

## Metric Definitions and Comparison Rules

- AAR measures native amino-acid recovery; CAAR restricts recovery to native contact residues.
- RMSD uses Cα correspondence and Kabsch alignment.
- Annotation/paratope contacts use a 4.5 Å heavy-atom cutoff. Interface and epitope metrics use the paper's 8 Å Cα cutoff.
- Compare a new 4G6J result with a baseline evaluated on that same case. Compare the published averages only with the same full split and source evaluation protocol.
