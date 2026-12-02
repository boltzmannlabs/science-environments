# Task 15: Antibody specialist vs reference — il36r igdesign cdr redesign

Task **15** · 5 Agent Scientist and 1 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_015_il36r_igdesign_cdr_redesign/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

**B_new_igdesign_1**: ABB2 HCDR2 scRMSD **0.3992** versus matched control 0.5628 angstrom — **29.07% favorable score change**. ABB2 HCDR2 only. Whole-Fv and HCDR3 endpoints do not improve.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| B_new_igdesign_1 | ABB2 HCDR2 scRMSD (angstrom) | 0.5628 | 0.3992 | -0.1636 | 29.07% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_006_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130/run.json) · [config](../../../../config/tasks/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130.json) · [results](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130/REPORT.md) |
| run_009_igdesign_abb2_abb3_specialist_20261128 | specialist | partial | chat: task15_subagent | [run](../../../../runs/task_015_il36r_igdesign_cdr_redesign/run_009_igdesign_abb2_abb3_specialist_20261128/run.json) · [config](../../../../config/tasks/task_015_il36r_igdesign_cdr_redesign/run_009_igdesign_abb2_abb3_specialist_20261128.json) · [results](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_009_igdesign_abb2_abb3_specialist_20261128/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_006_specialist_20261130

[Scientific report](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| member_id | route | selection | vh_mutations | mutation_positions_1based | vl_native | abb2_fv_A | abb2_hcdr3_A | abb3_fv_A | abb3_hcdr3_A |
|---|---|---|---|---|---|---|---|---|---|
| native_reference | control | unmodified Spesolimab native; separate baseline, not eligible winner | 0 |  | True | 0.4611 | 0.7567 | 0.6548 | 0.92 |
| A_igdesign_hcdr3_sel33 | A_reselect | HCDR3 CE ascending rank 33 (score=0.5703) | 4 | 98;99;100;107 | True | 0.5226 | 1.3866 | 0.7259 | 1.645 |
| A_igdesign_hcdr3_sel7 | A_reselect | HCDR3 CE ascending rank 7 (score=0.5737) | 5 | 98;99;100;101;107 | True | 0.5486 | 1.5925 | 0.7768 | 2.0621 |
| A_igdesign_hcdr3_sel20 | A_reselect | HCDR3 CE ascending rank 20 (score=0.5845) | 6 | 98;99;100;101;104;107 | True | 0.5597 | 1.1676 | 0.7989 | 2.2179 |
| A_igdesign_hcdr3_sel78 | A_reselect | HCDR3 CE ascending rank 78 (score=0.5889) | 3 | 98;100;107 | True | 0.5377 | 1.4664 | 0.7238 | 1.5584 |

[Complete shortlist](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 275 rows</summary>


Records: `run_006_specialist_20261130`, `run_009_igdesign_abb2_abb3_specialist_20261128`.


[benchmark_comparison.csv](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| scope | predictor | member | region | value_A | status | note |
|---|---|---|---|---|---|---|
| source_reported | ABB2 | unmodified_reference | HCDR1 | 0.6209 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB2 | unmodified_reference | HCDR2 | 0.3009 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB2 | unmodified_reference | HCDR3 | 0.6636 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB2 | unmodified_reference | HCDR123 | 0.5699 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB2 | unmodified_reference | Fv | 0.3777 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3 | unmodified_reference | HCDR1 | 0.6263 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3 | unmodified_reference | HCDR2 | 0.3967 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3 | unmodified_reference | HCDR3 | 1.1363 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3 | unmodified_reference | HCDR123 | 0.8428 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3 | unmodified_reference | Fv | 0.5498 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3-LM | unmodified_reference | HCDR1 | 1.1884 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3-LM | unmodified_reference | HCDR2 | 0.7102 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3-LM | unmodified_reference | HCDR3 | 1.2133 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3-LM | unmodified_reference | HCDR123 | 1.0856 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ABB3-LM | unmodified_reference | Fv | 0.6509 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ESMFold | unmodified_reference | HCDR1 | 1.0185 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ESMFold | unmodified_reference | HCDR2 | 0.6513 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ESMFold | unmodified_reference | HCDR3 | 3.3469 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ESMFold | unmodified_reference | HCDR123 | 2.2844 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| source_reported | ESMFold | unmodified_reference | Fv | 1.1768 | published_native_row | released Spesolimab control; separate scope; not a candidate |
| computed | ABB2 | native_reference | HCDR1 | 0.9478 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB2 | native_reference | HCDR2 | 0.5628 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB2 | native_reference | HCDR3 | 0.7567 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB2 | native_reference | HCDR123 | 0.7698 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB2 | native_reference | Fv | 0.4611 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB2 | A_igdesign_hcdr3_sel33 | HCDR1 | 0.8846 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel33 | HCDR2 | 0.4566 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel33 | HCDR3 | 1.3866 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel33 | HCDR123 | 1.0522 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel33 | Fv | 0.5226 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel7 | HCDR1 | 0.8842 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel7 | HCDR2 | 0.4398 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel7 | HCDR3 | 1.5925 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel7 | HCDR123 | 1.1685 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel7 | Fv | 0.5486 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel20 | HCDR1 | 1.1065 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel20 | HCDR2 | 0.6194 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel20 | HCDR3 | 1.1676 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel20 | HCDR123 | 1.0216 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel20 | Fv | 0.5597 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel78 | HCDR1 | 0.9471 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel78 | HCDR2 | 0.4511 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel78 | HCDR3 | 1.4664 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel78 | HCDR123 | 1.1118 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr3_sel78 | Fv | 0.5377 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel74 | HCDR1 | 0.8393 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel74 | HCDR2 | 0.7087 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel74 | HCDR3 | 1.2085 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel74 | HCDR123 | 0.9852 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel74 | Fv | 0.5501 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel66 | HCDR1 | 0.9936 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel66 | HCDR2 | 0.5382 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel66 | HCDR3 | 1.3411 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel66 | HCDR123 | 1.0657 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel66 | Fv | 0.521 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel47 | HCDR1 | 0.8036 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel47 | HCDR2 | 0.7181 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel47 | HCDR3 | 1.2402 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel47 | HCDR123 | 0.9955 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel47 | Fv | 0.5479 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel19 | HCDR1 | 0.8262 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel19 | HCDR2 | 0.6896 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel19 | HCDR3 | 1.2074 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel19 | HCDR123 | 0.9776 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_igdesign_hcdr123_sel19 | Fv | 0.5475 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel1 | HCDR1 | 1.5805 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel1 | HCDR2 | 1.0191 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel1 | HCDR3 | 2.6169 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel1 | HCDR123 | 1.9863 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel1 | Fv | 0.8547 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel2 | HCDR1 | 0.8796 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel2 | HCDR2 | 0.4383 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel2 | HCDR3 | 2.0448 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel2 | HCDR123 | 1.438 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel2 | Fv | 0.6168 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel3 | HCDR1 | 1.2757 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel3 | HCDR2 | 0.7522 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel3 | HCDR3 | 2.3185 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel3 | HCDR123 | 1.7118 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel3 | Fv | 0.782 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel4 | HCDR1 | 0.9233 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel4 | HCDR2 | 0.4619 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel4 | HCDR3 | 2.1859 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel4 | HCDR123 | 1.5337 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr3_sel4 | Fv | 0.6536 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel1 | HCDR1 | 1.1136 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel1 | HCDR2 | 0.7626 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel1 | HCDR3 | 1.8103 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel1 | HCDR123 | 1.3874 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel1 | Fv | 0.668 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel2 | HCDR1 | 1.2194 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel2 | HCDR2 | 0.4919 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel2 | HCDR3 | 2.565 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel2 | HCDR123 | 1.8204 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel2 | Fv | 0.7423 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel3 | HCDR1 | 1.3835 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel3 | HCDR2 | 0.7492 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel3 | HCDR3 | 1.9536 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel3 | HCDR123 | 1.5307 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel3 | Fv | 0.7362 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel4 | HCDR1 | 1.0807 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel4 | HCDR2 | 0.5665 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel4 | HCDR3 | 2.9626 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel4 | HCDR123 | 2.0462 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | A_antibmpnn_hcdr123_sel4 | Fv | 0.828 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_1 | HCDR1 | 0.879 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_1 | HCDR2 | 0.3992 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_1 | HCDR3 | 1.2465 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_1 | HCDR123 | 0.9655 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_1 | Fv | 0.4794 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_2 | HCDR1 | 0.8863 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_2 | HCDR2 | 0.4624 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_2 | HCDR3 | 1.365 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_2 | HCDR123 | 1.0411 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_2 | Fv | 0.5139 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_3 | HCDR1 | 1.1754 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_3 | HCDR2 | 0.6654 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_3 | HCDR3 | 1.4458 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_3 | HCDR123 | 1.1904 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_3 | Fv | 0.607 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_4 | HCDR1 | 1.3197 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_4 | HCDR2 | 0.745 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_4 | HCDR3 | 2.3696 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_4 | HCDR123 | 1.75 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_4 | Fv | 0.7875 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_5 | HCDR1 | 1.1841 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_5 | HCDR2 | 0.6716 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_5 | HCDR3 | 1.335 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_5 | HCDR123 | 1.1372 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | B_new_igdesign_5 | Fv | 0.5917 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | C_cons_hcdr3_TRVFYGEPYFDY_0 | HCDR1 | 1.131 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | C_cons_hcdr3_TRVFYGEPYFDY_0 | HCDR2 | 0.7133 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | C_cons_hcdr3_TRVFYGEPYFDY_0 | HCDR3 | 1.2973 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | C_cons_hcdr3_TRVFYGEPYFDY_0 | HCDR123 | 1.11 | new_candidate | predictor-specific; no averaging |
| computed | ABB2 | C_cons_hcdr3_TRVFYGEPYFDY_0 | Fv | 0.5902 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | native_reference | HCDR1 | 0.723 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB3 | native_reference | HCDR2 | 0.6825 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB3 | native_reference | HCDR3 | 0.92 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB3 | native_reference | HCDR123 | 0.8032 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB3 | native_reference | Fv | 0.6548 | native_control_gate_PASS | local matched 6U6U N/CA/C/O; native-first |
| computed | ABB3 | A_igdesign_hcdr3_sel33 | HCDR1 | 0.8865 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel33 | HCDR2 | 0.5445 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel33 | HCDR3 | 1.645 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel33 | HCDR123 | 1.212 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel33 | Fv | 0.7259 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel7 | HCDR1 | 0.8665 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel7 | HCDR2 | 0.5526 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel7 | HCDR3 | 2.0621 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel7 | HCDR123 | 1.4574 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel7 | Fv | 0.7768 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel20 | HCDR1 | 0.8959 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel20 | HCDR2 | 0.5815 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel20 | HCDR3 | 2.2179 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel20 | HCDR123 | 1.5602 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel20 | Fv | 0.7989 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel78 | HCDR1 | 0.9413 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel78 | HCDR2 | 0.5278 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel78 | HCDR3 | 1.5584 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel78 | HCDR123 | 1.172 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr3_sel78 | Fv | 0.7238 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel74 | HCDR1 | 0.6024 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel74 | HCDR2 | 0.6511 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel74 | HCDR3 | 1.3084 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel74 | HCDR123 | 0.979 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel74 | Fv | 0.7139 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel66 | HCDR1 | 0.6418 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel66 | HCDR2 | 0.7108 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel66 | HCDR3 | 1.3251 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel66 | HCDR123 | 1.0072 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel66 | Fv | 0.7004 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel47 | HCDR1 | 0.6194 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel47 | HCDR2 | 0.6785 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel47 | HCDR3 | 1.1569 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel47 | HCDR123 | 0.9027 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel47 | Fv | 0.692 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel19 | HCDR1 | 0.6437 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel19 | HCDR2 | 0.6917 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel19 | HCDR3 | 1.2736 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel19 | HCDR123 | 0.9748 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_igdesign_hcdr123_sel19 | Fv | 0.701 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel1 | HCDR1 | 1.133 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel1 | HCDR2 | 0.4997 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel1 | HCDR3 | 1.1871 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel1 | HCDR123 | 1.0208 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel1 | Fv | 0.7091 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel2 | HCDR1 | 0.8159 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel2 | HCDR2 | 0.4902 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel2 | HCDR3 | 1.3035 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel2 | HCDR123 | 0.9935 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel2 | Fv | 0.6903 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel3 | HCDR1 | 1.2277 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel3 | HCDR2 | 0.568 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel3 | HCDR3 | 1.8554 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel3 | HCDR123 | 1.4136 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel3 | Fv | 0.8132 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel4 | HCDR1 | 0.7912 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel4 | HCDR2 | 0.4634 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel4 | HCDR3 | 1.2802 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel4 | HCDR123 | 0.9709 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr3_sel4 | Fv | 0.6597 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel1 | HCDR1 | 0.6104 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel1 | HCDR2 | 0.5815 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel1 | HCDR3 | 1.0239 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel1 | HCDR123 | 0.8077 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel1 | Fv | 0.6621 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel2 | HCDR1 | 0.936 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel2 | HCDR2 | 0.8499 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel2 | HCDR3 | 1.7122 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel2 | HCDR123 | 1.3089 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel2 | Fv | 0.74 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel3 | HCDR1 | 0.7501 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel3 | HCDR2 | 0.8734 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel3 | HCDR3 | 1.1541 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel3 | HCDR123 | 0.9744 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel3 | Fv | 0.6665 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel4 | HCDR1 | 0.8222 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel4 | HCDR2 | 0.6867 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel4 | HCDR3 | 1.6937 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel4 | HCDR123 | 1.2479 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | A_antibmpnn_hcdr123_sel4 | Fv | 0.7296 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_1 | HCDR1 | 0.8032 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_1 | HCDR2 | 0.5989 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_1 | HCDR3 | 2.2272 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_1 | HCDR123 | 1.5533 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_1 | Fv | 0.7944 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_2 | HCDR1 | 0.9506 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_2 | HCDR2 | 0.565 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_2 | HCDR3 | 1.8353 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_2 | HCDR123 | 1.339 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_2 | Fv | 0.7585 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_3 | HCDR1 | 0.9153 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_3 | HCDR2 | 0.5712 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_3 | HCDR3 | 1.7212 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_3 | HCDR123 | 1.2658 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_3 | Fv | 0.7332 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_4 | HCDR1 | 0.9296 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_4 | HCDR2 | 0.5746 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_4 | HCDR3 | 2.5287 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_4 | HCDR123 | 1.7555 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_4 | Fv | 0.8678 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_5 | HCDR1 | 1.0155 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_5 | HCDR2 | 0.5607 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_5 | HCDR3 | 1.8295 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_5 | HCDR123 | 1.3487 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | B_new_igdesign_5 | Fv | 0.7744 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | C_cons_hcdr3_TRVFYGEPYFDY_0 | HCDR1 | 0.9324 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | C_cons_hcdr3_TRVFYGEPYFDY_0 | HCDR2 | 0.5088 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | C_cons_hcdr3_TRVFYGEPYFDY_0 | HCDR3 | 1.5222 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | C_cons_hcdr3_TRVFYGEPYFDY_0 | HCDR123 | 1.1469 | new_candidate | predictor-specific; no averaging |
| computed | ABB3 | C_cons_hcdr3_TRVFYGEPYFDY_0 | Fv | 0.7194 | new_candidate | predictor-specific; no averaging |
| prior_computed | ABB2 | prior_best_candidate | Fv | 0.521 | prior_baseline | prior run valid negative; bytes preserved |
| prior_computed | ABB2 | prior_native | Fv | 0.4611 | prior_baseline | prior run valid negative; bytes preserved |
| unavailable | Boltz2 | native_reference | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_igdesign_hcdr3_sel33 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_igdesign_hcdr3_sel7 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_igdesign_hcdr3_sel20 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_igdesign_hcdr3_sel78 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_igdesign_hcdr123_sel74 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_igdesign_hcdr123_sel66 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_igdesign_hcdr123_sel47 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_igdesign_hcdr123_sel19 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_antibmpnn_hcdr3_sel1 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_antibmpnn_hcdr3_sel2 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_antibmpnn_hcdr3_sel3 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_antibmpnn_hcdr3_sel4 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_antibmpnn_hcdr123_sel1 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_antibmpnn_hcdr123_sel2 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_antibmpnn_hcdr123_sel3 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | A_antibmpnn_hcdr123_sel4 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | B_new_igdesign_1 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | B_new_igdesign_2 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | B_new_igdesign_3 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | B_new_igdesign_4 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | B_new_igdesign_5 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |
| unavailable | Boltz2 | C_cons_hcdr3_TRVFYGEPYFDY_0 | Fv |  | external_queue_pending | original accepted jobs; no resubmission; UNAVAILABLE not zero |


</details>

<details>
<summary>Table 2: chat-observed table — 106 rows</summary>


Records: `run_009_igdesign_abb2_abb3_specialist_20261128`.


[benchmark_comparison.csv](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_009_igdesign_abb2_abb3_specialist_20261128/artifacts/run_001_subagent_20261128t051639z/il36r_results/benchmark_comparison.csv). Byte-identical copies are displayed once.


| scope | predictor | member | region | value_A | status | note |
|---|---|---|---|---|---|---|
| source_reported | ABB2 | unmodified_reference | HCDR1 | 0.6209 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB2 | unmodified_reference | HCDR2 | 0.3009 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB2 | unmodified_reference | HCDR3 | 0.6636 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB2 | unmodified_reference | HCDR123 | 0.5699 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB2 | unmodified_reference | Fv | 0.3777 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3 | unmodified_reference | HCDR1 | 0.6263 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3 | unmodified_reference | HCDR2 | 0.3967 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3 | unmodified_reference | HCDR3 | 1.1363 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3 | unmodified_reference | HCDR123 | 0.8428 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3 | unmodified_reference | Fv | 0.5498 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3-LM | unmodified_reference | HCDR1 | 1.1884 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3-LM | unmodified_reference | HCDR2 | 0.7102 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3-LM | unmodified_reference | HCDR3 | 1.2133 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3-LM | unmodified_reference | HCDR123 | 1.0856 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ABB3-LM | unmodified_reference | Fv | 0.6509 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ESMFold | unmodified_reference | HCDR1 | 1.0185 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ESMFold | unmodified_reference | HCDR2 | 0.6513 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ESMFold | unmodified_reference | HCDR3 | 3.3469 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ESMFold | unmodified_reference | HCDR123 | 2.2844 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| source_reported | ESMFold | unmodified_reference | Fv | 1.1768 | published_native_control | released Spesolimab native row; not a candidate score; not comparable across predictors |
| computed | ABB2 | unmodified_reference | HCDR1 | 0.9478 | native_control_gate_PASS | local rank-0 unrefined model, 6u6u VH119/VL108 N/CA/C/O Kabsch; within pre-frozen tolerance of published ABB2 row; NOT Boltz2 |
| computed | ABB2 | unmodified_reference | HCDR2 | 0.5628 | native_control_gate_PASS | local rank-0 unrefined model, 6u6u VH119/VL108 N/CA/C/O Kabsch; within pre-frozen tolerance of published ABB2 row; NOT Boltz2 |
| computed | ABB2 | unmodified_reference | HCDR3 | 0.7567 | native_control_gate_PASS | local rank-0 unrefined model, 6u6u VH119/VL108 N/CA/C/O Kabsch; within pre-frozen tolerance of published ABB2 row; NOT Boltz2 |
| computed | ABB2 | unmodified_reference | HCDR123 | 0.7698 | native_control_gate_PASS | local rank-0 unrefined model, 6u6u VH119/VL108 N/CA/C/O Kabsch; within pre-frozen tolerance of published ABB2 row; NOT Boltz2 |
| computed | ABB2 | unmodified_reference | Fv | 0.4611 | native_control_gate_PASS | local rank-0 unrefined model, 6u6u VH119/VL108 N/CA/C/O Kabsch; within pre-frozen tolerance of published ABB2 row; NOT Boltz2 |
| computed | ABB2 | igdesign_hcdr3_top1 | HCDR1 | 0.8846 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top1 | HCDR2 | 0.4566 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top1 | HCDR3 | 1.3866 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top1 | HCDR123 | 1.0522 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top1 | Fv | 0.5226 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top2 | HCDR1 | 0.8842 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top2 | HCDR2 | 0.4398 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top2 | HCDR3 | 1.5925 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top2 | HCDR123 | 1.1685 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top2 | Fv | 0.5486 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top3 | HCDR1 | 1.1065 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top3 | HCDR2 | 0.6194 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top3 | HCDR3 | 1.1676 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top3 | HCDR123 | 1.0216 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr3_top3 | Fv | 0.5597 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top1 | HCDR1 | 0.8393 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top1 | HCDR2 | 0.7087 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top1 | HCDR3 | 1.2085 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top1 | HCDR123 | 0.9852 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top1 | Fv | 0.5501 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top2 | HCDR1 | 0.9936 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top2 | HCDR2 | 0.5382 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top2 | HCDR3 | 1.3411 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top2 | HCDR123 | 1.0657 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top2 | Fv | 0.521 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top3 | HCDR1 | 0.8036 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top3 | HCDR2 | 0.7181 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top3 | HCDR3 | 1.2402 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top3 | HCDR123 | 0.9955 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | igdesign_hcdr123_top3 | Fv | 0.5479 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top1 | HCDR1 | 1.115 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top1 | HCDR2 | 0.6185 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top1 | HCDR3 | 2.0761 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top1 | HCDR123 | 1.5205 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top1 | Fv | 0.7149 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top2 | HCDR1 | 0.8911 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top2 | HCDR2 | 0.4561 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top2 | HCDR3 | 2.2791 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top2 | HCDR123 | 1.585 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top2 | Fv | 0.6667 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top3 | HCDR1 | 1.2507 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top3 | HCDR2 | 0.815 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top3 | HCDR3 | 2.8417 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top3 | HCDR123 | 2.0242 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr3_top3 | Fv | 0.8336 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top1 | HCDR1 | 1.4221 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top1 | HCDR2 | 0.672 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top1 | HCDR3 | 1.7927 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top1 | HCDR123 | 1.4436 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top1 | Fv | 0.7119 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top2 | HCDR1 | 1.1283 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top2 | HCDR2 | 0.526 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top2 | HCDR3 | 2.1982 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top2 | HCDR123 | 1.5854 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top2 | Fv | 0.7362 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top3 | HCDR1 | 1.3512 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top3 | HCDR2 | 0.8973 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top3 | HCDR3 | 2.6203 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top3 | HCDR123 | 1.9221 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | ABB2 | antibmpnn_hcdr123_top3 | Fv | 0.8729 | candidate | local predictor-specific independent-method; native VL + framework preserved |
| computed | IgDesign | hcdr3_1shot | hcdr3 | 0.5833333333333334 | AAR_0_to_1_higher | AAR (not angstrom); budget=1shot, n=1; native in evaluator |
| computed | IgDesign | hcdr3_100 | hcdr3 | 0.8333333333333334 | AAR_0_to_1_higher | AAR (not angstrom); budget=best100, n=100; native in evaluator |
| computed | IgDesign | hcdr123_1shot | hcdr1 | 0.75 | AAR_0_to_1_higher | AAR (not angstrom); budget=1shot, n=1; native in evaluator |
| computed | IgDesign | hcdr123_1shot | hcdr2 | 0.625 | AAR_0_to_1_higher | AAR (not angstrom); budget=1shot, n=1; native in evaluator |
| computed | IgDesign | hcdr123_1shot | hcdr3 | 0.5833333333333334 | AAR_0_to_1_higher | AAR (not angstrom); budget=1shot, n=1; native in evaluator |
| computed | IgDesign | hcdr123_100 | hcdr1 | 1.0 | AAR_0_to_1_higher | AAR (not angstrom); budget=best100, n=100; native in evaluator |
| computed | IgDesign | hcdr123_100 | hcdr2 | 0.75 | AAR_0_to_1_higher | AAR (not angstrom); budget=best100, n=100; native in evaluator |
| computed | IgDesign | hcdr123_100 | hcdr3 | 0.8333333333333334 | AAR_0_to_1_higher | AAR (not angstrom); budget=best100, n=100; native in evaluator |
| unavailable | Boltz2 | reference | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | igdesign_hcdr3_top1 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | igdesign_hcdr3_top2 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | igdesign_hcdr3_top3 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | igdesign_hcdr123_top1 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | igdesign_hcdr123_top2 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | igdesign_hcdr123_top3 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | antibmpnn_hcdr3_top1 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | antibmpnn_hcdr3_top2 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | antibmpnn_hcdr3_top3 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | antibmpnn_hcdr123_top1 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | antibmpnn_hcdr123_top2 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |
| unavailable | Boltz2 | antibmpnn_hcdr123_top3 | Fv |  | external_queue_pending | 13 jobs accepted/unknown &gt;7h; no metrics; not resubmitted; UNAVAILABLE not zero |


</details>


[Evaluation guide](../../README.md).
