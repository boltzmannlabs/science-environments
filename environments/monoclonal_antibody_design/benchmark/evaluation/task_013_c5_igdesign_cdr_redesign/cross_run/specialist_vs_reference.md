# Task 13: Antibody specialist vs reference — c5 igdesign cdr redesign

Task **13** · 2 Agent Scientist and 2 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_013_c5_igdesign_cdr_redesign/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

C5 candidate-to-predicted-native ESMFold Fv RMSD: ig123_s084 0.263 Å. Published native-to-crystal RMSD is a different endpoint.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_subagent_20261128T051639Z | specialist | completed | scientific record | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/REPORT.md) |
| run_003_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_003_specialist_20261130/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_003_specialist_20261130.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_003_specialist_20261130/REPORT.md) |
| run_006_igdesign_esmfold_specialist_20261128 | specialist | partial | chat: task13_subagent | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_006_igdesign_esmfold_specialist_20261128/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_006_igdesign_esmfold_specialist_20261128.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_006_igdesign_esmfold_specialist_20261128/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

### Campaign subagent run: run_001_subagent_20261128T051639Z

A fresh end-to-end IgDesign reconstruction run was executed under the campaign subagent. Its outputs are additive; the two earlier completed runs above are preserved unchanged.

| Scope / budget | Samples | HCDR1 AAR (mean/max) | HCDR2 AAR (mean/max) | HCDR3 AAR (mean/max) | Joint HCDR123 (mean/max) |
| --- | --- | --- | --- | --- | --- |
| IgDesign HCDR3, 1-shot | 1 | protected | protected | 0.4667 / 0.4667 | — |
| IgDesign HCDR3, 100-pool | 100 | protected | protected | 0.5073 / 0.6667 | — |
| IgDesign HCDR123, 1-shot | 1 | 0.6250 / 0.6250 | 0.6250 / 0.6250 | 0.4667 / 0.4667 | 0.5484 / 0.5484 |
| IgDesign HCDR123, 100-pool | 100 | 0.6388 / 0.7500 | 0.7525 / 0.8750 | 0.5160 / 0.7333 | 0.6087 / 0.7419 |

All 202 designed CDRs held the native loop length. No full native recovery occurred. 1-shot and best-of-100 are separate executions; per-CDR maxima need not co-occur in one sequence.

#### Matched structural consistency (ESMFold, A; lower is closer)

Native + four distinct candidates were predicted with the identical local ESMFold configuration; CA atoms were fitted on VH non-CDR plus all VL, with the 15-residue linker excluded. The comparator is the same-predictor native model, not the crystal structure. Native-vs-native self-check is 0.000 A.

| Candidate | Fv | HCDR1 | HCDR2 | HCDR3 | HCDR123 | pLDDT |
| --- | --- | --- | --- | --- | --- | --- |
| ig3_s082 | 0.386 | 0.240 | 0.205 | 1.441 | 1.015 | 87.61 |
| ig3_s096 | 0.459 | 0.193 | 0.151 | 1.738 | 1.216 | 87.41 |
| ig123_s084 | 0.263 | 0.208 | 0.373 | 0.924 | 0.678 | 87.99 |
| ig123_s005 | 0.500 | 0.347 | 1.875 | 1.272 | 1.312 | 87.55 |

`ig123_s084` is closest to the predicted-native geometry; `ig123_s005` carries a genuine 1.875 A HCDR2 deviation and is retained as a measured result. These candidate values answer a different question from the native-versus-crystal scores above and are not comparable to the released ABB2/ABB3/ESMFold positive-control rows, whose predictor/geometry/alignment are not matched to this run. No binding or functional inference is made.

Saved evidence: [report](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/scientific_report.md), [metrics](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/metrics.json), [shortlist](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/shortlist.csv).

## Workflow outcomes

### run_001_subagent_20261128T051639Z

[Scientific report](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | candidate_id | scope | sample_index | native_hcdr3_aar | joint_hcdr123_aar | vl_identical | framework_protected | esmf_fv_scrmsd_A | esmf_hcdr3_scrmsd_A |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ig123_s084 | hcdr123_100 | 84 | 0.7333 | 0.7419 | yes | yes | 0.263 | 0.924 |
| 2 | ig123_s005 | hcdr123_100 | 5 | 0.6667 | 0.6774 | yes | yes | 0.5 | 1.272 |
| 3 | ig3_s082 | hcdr3_100 | 82 | 0.6667 | 0.6667 | yes | yes | 0.386 | 1.441 |
| 4 | ig3_s096 | hcdr3_100 | 96 | 0.6667 | 0.6667 | yes | yes | 0.459 | 1.738 |

[Complete shortlist](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/shortlist.csv).

### run_003_specialist_20261130

[Scientific report](../../../../results/task_013_c5_igdesign_cdr_redesign/run_003_specialist_20261130/scientific_report.md).

Same saved shortlist as `run_001_subagent_20261128T051639Z`; displayed once above.

[Shortlist for this record](../../../../results/task_013_c5_igdesign_cdr_redesign/run_003_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 12 rows</summary>


Records: `run_001_subagent_20261128T051639Z`, `run_003_specialist_20261130`, `run_006_igdesign_esmfold_specialist_20261128`.


[benchmark_comparison.csv](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/benchmark_comparison.csv). Byte-identical copies are displayed once.


| row_type | scope | predictor | sample_budget | HCDR1 | HCDR2 | HCDR3 | HCDR123 | Fv | comparability | note |
|---|---|---|---|---|---|---|---|---|---|---|
| published_reference_positive_control | released CSV / reference.md | ABB2 | source-reported | 1.1479 | 1.0812 | 2.2289 | 1.7452 | 1.295 | source-reported; comparable only when predictor/reference geometry/atoms/mapping/alignment agree | not a candidate of this run |
| published_reference_positive_control | released CSV / reference.md | ABB3 | source-reported | 1.3176 | 1.1441 | 2.3998 | 1.8901 | 1.3017 | source-reported; comparable only when predictor/reference geometry/atoms/mapping/alignment agree | not a candidate of this run |
| published_reference_positive_control | released CSV / reference.md | ABB3-LM | source-reported | 1.2023 | 1.1968 | 1.8354 | 1.5403 | 1.2441 | source-reported; comparable only when predictor/reference geometry/atoms/mapping/alignment agree | not a candidate of this run |
| published_reference_positive_control | released CSV / reference.md | ESMFold | source-reported | 0.8494 | 1.0668 | 1.662 | 1.3477 | 1.2044 | source-reported; comparable only when predictor/reference geometry/atoms/mapping/alignment agree | not a candidate of this run |
| executed_native_recovery | hcdr3_1shot | IgDesign local fp16 | 1 |  |  | 0.4667 |  |  | mean AAR 0-1; native in evaluator | HCDR1/2 protected in HCDR3-only scope |
| executed_native_recovery | hcdr3_100 | IgDesign local fp16 | 100 |  |  | 0.5073 |  |  | mean AAR 0-1; native in evaluator | HCDR1/2 protected in HCDR3-only scope |
| executed_native_recovery | hcdr123_1shot | IgDesign local fp16 | 1 | 0.625 | 0.625 | 0.4667 | 0.5484 |  | mean AAR 0-1; native in evaluator | HCDR1/2 protected in HCDR3-only scope |
| executed_native_recovery | hcdr123_100 | IgDesign local fp16 | 100 | 0.6388 | 0.7525 | 0.516 | 0.6087 |  | mean AAR 0-1; native in evaluator | HCDR1/2 protected in HCDR3-only scope |
| executed_structural_consistency | ig123_s084 | ESMFold local | 1 model | 0.208 | 0.373 | 0.924 | 0.678 | 0.263 | same-predictor native comparator; CA framework fit; Angstrom | candidate deviation from predicted native Fv, not native-vs-crystal |
| executed_structural_consistency | ig123_s005 | ESMFold local | 1 model | 0.347 | 1.875 | 1.272 | 1.312 | 0.5 | same-predictor native comparator; CA framework fit; Angstrom | candidate deviation from predicted native Fv, not native-vs-crystal |
| executed_structural_consistency | ig3_s082 | ESMFold local | 1 model | 0.24 | 0.205 | 1.441 | 1.015 | 0.386 | same-predictor native comparator; CA framework fit; Angstrom | candidate deviation from predicted native Fv, not native-vs-crystal |
| executed_structural_consistency | ig3_s096 | ESMFold local | 1 model | 0.193 | 0.151 | 1.738 | 1.216 | 0.459 | same-predictor native comparator; CA framework fit; Angstrom | candidate deviation from predicted native Fv, not native-vs-crystal |


</details>

<details>
<summary>Table 2: chat-observed table — 14 rows</summary>


Records: `run_006_igdesign_esmfold_specialist_20261128`.


[benchmark_comparison.csv](../../../../results/task_013_c5_igdesign_cdr_redesign/run_006_igdesign_esmfold_specialist_20261128/artifacts/run_002_igdesign_reconstruction/benchmark_comparison.csv). Byte-identical copies are displayed once.


| scope_budget | cdr | n | mean_aar | max_aar | n_full_recovery |
|---|---|---|---|---|---|
| hcdr3 1-shot | HCDR3 | 1 | 0.4667 | 0.4667 | 0 |
| hcdr3 best-of-100 | HCDR3 | 100 | 0.5193 | 0.6667 | 0 |
| hcdr123 1-shot | HCDR1 | 1 | 0.625 | 0.625 | 0 |
| hcdr123 1-shot | HCDR2 | 1 | 0.5 | 0.5 | 0 |
| hcdr123 1-shot | HCDR3 | 1 | 0.5333 | 0.5333 | 0 |
| hcdr123 best-of-100 | HCDR1 | 100 | 0.645 | 0.75 | 0 |
| hcdr123 best-of-100 | HCDR2 | 100 | 0.725 | 0.875 | 0 |
| hcdr123 best-of-100 | HCDR3 | 100 | 0.516 | 0.6667 | 0 |
| released HCDR3-only IF row | HCDR1 | 62 | 1.0 | 1.0 |  |
| released HCDR3-only IF row | HCDR2 | 62 | 1.0 | 1.0 |  |
| released HCDR3-only IF row | HCDR3 | 62 | 0.4828 | 0.5333 |  |
| released HCDR123 IF row | HCDR1 | 67 | 0.625 | 0.625 |  |
| released HCDR123 IF row | HCDR2 | 67 | 0.75 | 0.75 |  |
| released HCDR123 IF row | HCDR3 | 67 | 0.4776 | 0.5333 |  |


</details>


[Evaluation guide](../../README.md).
