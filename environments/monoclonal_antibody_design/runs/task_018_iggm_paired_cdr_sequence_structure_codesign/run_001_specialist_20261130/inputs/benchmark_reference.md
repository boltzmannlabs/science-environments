# Benchmark: VISTA / SNS-101: Six-CDR Sequence/Structure Reconstruction

**Task ID:** `task_018_iggm_paired_cdr_sequence_structure_codesign`

**Task:** [VISTA / SNS-101: Six-CDR Sequence/Structure Reconstruction](../../../tasks/monoclonal_antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign.md)

**Document role:** Published computational reference; calculated task results belong in a future `comparison.md`.

## Target and Published Comparison Scope

**Task case:** Human VISTA–SNS-101, PDB 8TBQ, author chains H/L/P; six-CDR reconstruction.

**Published population:** IgGM's SAb-2023H2-Ab antibody test set. The table is from the ICLR 2025 conference paper and does not report VISTA-specific performance. The task's 8TBQ case is a custom evaluation outside that source population.

## Paper-Reported Computational Results

**Source:** [IgGM, ICLR 2025, Table 2](https://proceedings.iclr.cc/paper_files/paper/2025/file/fa5b423e24b442180bcd4e13ae75a27f-Paper-Conference.pdf), plain `IgGM` column; [author results page](https://iggm.rubo.wang/).

| CDR | Amino-acid recovery ↑ | Backbone RMSD (Å) ↓ |
| --- | --- | --- |
| H1 | 0.740 | 0.555 |
| H2 | 0.644 | 0.486 |
| H3 | 0.360 | 2.131 |
| L1 | 0.750 | 0.589 |
| L2 | 0.743 | 0.378 |
| L3 | 0.635 | 0.847 |

Values retain the paper's reported precision.

## Metric Definitions and Comparison Rules

- AAR is calculated separately for each heavy- and light-chain CDR.
- Backbone RMSD requires matched residues, backbone atoms and source alignment conventions.
- The paper generates five samples per example; retain its sampling and aggregation for source-population reproduction.
- Keep plain IgGM and AF3-initialized results separate. Record the actual checkpoint; a later IgGM model is a separate comparator.
- Report new 8TBQ results separately from the published test-set averages.
