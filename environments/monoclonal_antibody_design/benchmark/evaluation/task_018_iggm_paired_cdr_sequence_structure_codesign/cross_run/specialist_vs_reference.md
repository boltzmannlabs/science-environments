# Task 18: Antibody specialist vs reference — iggm paired cdr sequence structure codesign

Task **18** · 1 specialist scientific records · 1 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_018_iggm_paired_cdr_sequence_structure_codesign/reference.md).

[Antibody specialist vs reference](specialist_vs_reference.md)

## Best verified specialist results

Ten IgGM candidates evaluated for sequence eligibility; zero satisfy the required native CDR lengths.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_specialist_20261130/run.json) · [config](../../../../config/tasks/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_specialist_20261130.json) · [results](../../../../results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_specialist_20261130/REPORT.md) |
| run_002_iggm_cdr_codesign_specialist_20261128 | specialist | partial | chat: task18_subagent | [run](../../../../runs/task_018_iggm_paired_cdr_sequence_structure_codesign/run_002_iggm_cdr_codesign_specialist_20261128/run.json) · [config](../../../../config/tasks/task_018_iggm_paired_cdr_sequence_structure_codesign/run_002_iggm_cdr_codesign_specialist_20261128.json) · [results](../../../../results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_002_iggm_cdr_codesign_specialist_20261128/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_001_specialist_20261130

[Scientific report](../../../../results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | candidate_id | method | eligible | E3_contacts | E4_clashes | E5_violations |
|---|---|---|---|---|---|---|
| 1 | WF_A_20261130_s0 | WF_A | 0 | 198.0 | 9.0 | 0.0 |
| 2 | WF_A_20261128_s0 | WF_A | 0 | 187.0 | 2.0 | 0.0 |
| 3 | WF_A_20261129_s0 | WF_A | 0 | 185.0 | 7.0 | 0.0 |
| 4 | WF_B_20261131_s0 | WF_B | 0 | 147.0 | 11.0 | 0.0 |
| 5 | WF_A_20261131_s0 | WF_A | 0 | 80.0 | 4.0 | 0.0 |

[Complete shortlist](../../../../results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 24 rows</summary>


Records: `run_001_specialist_20261130`, `run_002_iggm_cdr_codesign_specialist_20261128`.


[benchmark_comparison.csv](../../../../results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| endpoint | region | source | value | units | scope |
|---|---|---|---|---|---|
| AAR | H1 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.74 | fraction | source_reported_population |
| AAR | H1 | computed_8TBQ_run001 | 0.6167 | fraction | computed_single_case_n=10 |
| backbone_RMSD | H1 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.555 | Angstrom | source_reported_population |
| backbone_RMSD | H1 | computed_8TBQ_run001 | 13.276 | Angstrom | computed_single_case_NCACO_framework_fit |
| AAR | H2 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.644 | fraction | source_reported_population |
| AAR | H2 | computed_8TBQ_run001 | 0.1 | fraction | computed_single_case_n=10 |
| backbone_RMSD | H2 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.486 | Angstrom | source_reported_population |
| backbone_RMSD | H2 | computed_8TBQ_run001 | 13.346 | Angstrom | computed_single_case_NCACO_framework_fit |
| AAR | H3 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.36 | fraction | source_reported_population |
| AAR | H3 | computed_8TBQ_run001 | 0.1235 | fraction | computed_single_case_n=10 |
| backbone_RMSD | H3 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 2.131 | Angstrom | source_reported_population |
| backbone_RMSD | H3 | computed_8TBQ_run001 | 14.071 | Angstrom | computed_single_case_NCACO_framework_fit |
| AAR | L1 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.75 | fraction | source_reported_population |
| AAR | L1 | computed_8TBQ_run001 | 0.775 | fraction | computed_single_case_n=10 |
| backbone_RMSD | L1 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.589 | Angstrom | source_reported_population |
| backbone_RMSD | L1 | computed_8TBQ_run001 | 12.193 | Angstrom | computed_single_case_NCACO_framework_fit |
| AAR | L2 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.743 | fraction | source_reported_population |
| AAR | L2 | computed_8TBQ_run001 | 0.0857 | fraction | computed_single_case_n=10 |
| backbone_RMSD | L2 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.378 | Angstrom | source_reported_population |
| backbone_RMSD | L2 | computed_8TBQ_run001 | 12.335 | Angstrom | computed_single_case_NCACO_framework_fit |
| AAR | L3 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.635 | fraction | source_reported_population |
| AAR | L3 | computed_8TBQ_run001 | 0.0778 | fraction | computed_single_case_n=10 |
| backbone_RMSD | L3 | paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab | 0.847 | Angstrom | source_reported_population |
| backbone_RMSD | L3 | computed_8TBQ_run001 | 12.687 | Angstrom | computed_single_case_NCACO_framework_fit |


</details>


[Evaluation guide](../../README.md).
