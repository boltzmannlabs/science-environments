# Task 13: Agent Scientist vs reference — c5 igdesign cdr redesign

Task **13** · 2 Agent Scientist and 2 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_013_c5_igdesign_cdr_redesign/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_antibmpnn_matched | Agent Scientist | completed | scientific record | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/REPORT.md) |
| run_002_igdesign_reconstruction | Agent Scientist | completed | scientific record | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/REPORT.md) |
| run_004_antibmpnn_esmfold_normal_20261112 | Agent Scientist | partial | chat: task13 | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_004_antibmpnn_esmfold_normal_20261112/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_004_antibmpnn_esmfold_normal_20261112.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_004_antibmpnn_esmfold_normal_20261112/REPORT.md) |
| run_005_antibmpnn_igdesign_normal_20261116 | Agent Scientist | partial | chat: task13_1 | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_005_antibmpnn_igdesign_normal_20261116/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_005_antibmpnn_igdesign_normal_20261116.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_005_antibmpnn_igdesign_normal_20261116/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## Complement C5: benchmark comparison


Two completed runs compare Eculizumab heavy-CDR reconstruction by AntiBMPNN and IgDesign. IgDesign recovered up to 0.6667 of native HCDR3 positions in each 100-sample scope; AntiBMPNN reached 0.4000. Six selected designs were evaluated by both Boltz2 and ESMFold.

### Completed workflows

| Completed run | Method and scope | Saved output |
| --- | --- | --- |
| `run_001_antibmpnn_matched` | AntiBMPNN HCDR3-only and HCDR123 redesign; shared structural evaluation | 100 sequences per scope; 2 AntiBMPNN + 4 IgDesign candidates + reference; 14 structural models |
| `run_002_igdesign_reconstruction` | IgDesign masked native reconstruction | 1-shot + 100-sample pool per scope; 202 sequences; 4 candidates evaluated in run_001 |

The AntiBMPNN run's candidate table includes 200 sequences generated there and four imported IgDesign evaluation entries. Those four are labelled with their source run and are not additional AntiBMPNN generations.

### Native-sequence recovery

| Method and scope | Samples | Mean HCDR1 AAR | Mean HCDR2 AAR | Mean HCDR3 AAR | Maximum HCDR3 AAR |
| --- | --- | --- | --- | --- | --- |
| IgDesign HCDR3, 1-shot | 1 | — | — | 0.4667 | 0.4667 |
| IgDesign HCDR3, 100-sample pool | 100 | — | — | 0.5193 | 0.6667 |
| IgDesign HCDR123, 1-shot | 1 | 0.6250 | 0.5000 | 0.5333 | 0.5333 |
| IgDesign HCDR123, 100-sample pool | 100 | 0.6450 | 0.7250 | 0.5160 | 0.6667 |
| AntiBMPNN HCDR3, 100-sample pool | 100 | 1.0000 | 1.0000 | 0.2827 | 0.4000 |
| AntiBMPNN HCDR123, 100-sample pool | 100 | 0.6262 | 0.6275 | 0.2820 | 0.4000 |

AAR uses VH positions 26–33, 51–58 and 97–111 for HCDR1, HCDR2 and HCDR3. Framework and VL remain fixed; HCDR1/2 are also protected in the HCDR3-only scope. The single-sample rows are separate executions from the 100-sample pools. IgDesign HCDR123 per-CDR maxima in the 100-sample pool are 0.7500, 0.8750 and 0.6667; these maxima need not occur in one sequence.

The released CSV's inverse-folding sequence rows give HCDR3 AAR means/maxima of 0.4828/0.5333 for the 62 HCDR3-only rows and 0.4776/0.5333 for the 67 HCDR123 rows. These values are derived from the released sequence set; that set is not a published 1-shot or best-of-100 reconstruction panel.

### Native control against the experimental structure

| Predictor | Fv scRMSD (Å) | HCDR3 scRMSD (Å) | HCDR123 scRMSD (Å) |
| --- | --- | --- | --- |
| boltz2 | 1.1610 | 1.7256 | 1.4351 |
| esmfold | 1.2664 | 2.2404 | 1.7187 |

The native control is compared with the prepared 5I5K crystal Fv using Cα atoms, after a single Kabsch fit on VH non-CDR residues plus all VL residues. The released positive-control Fv range is 1.2044–1.3017 Å across four predictors. Our Boltz2 control (1.1610 Å) is below that range; our ESMFold control (1.2664 Å) is within it. Prediction and evaluator differences prevent treating this as an exact reproduction of the released scores.

### Candidate consistency against the same-predictor native model

| Candidate | Boltz2 Fv (Å) ↓ | Boltz2 HCDR3 (Å) ↓ | ESMFold Fv (Å) ↓ | ESMFold HCDR3 (Å) ↓ |
| --- | --- | --- | --- | --- |
| `ab_hcdr123_s065` | 0.777 | 2.718 | 0.356 | 1.235 |
| `ab_hcdr3only_s045` | 0.441 | 1.419 | 0.221 | 0.841 |
| `ig_hcdr123_s063` | 0.631 | 2.332 | 0.594 | 2.262 |
| `ig_hcdr123_s069` | 0.374 | 0.712 | 0.204 | 0.587 |
| `ig_hcdr3_s002` | 0.371 | 1.021 | 0.162 | 0.525 |
| `ig_hcdr3_s031` | 0.437 | 1.083 | 0.139 | 0.362 |

Candidate geometry uses the same Cα/framework fit, with the native model from the corresponding predictor as comparator. ESMFold predicts VH–linker–VL; the 15-residue linker is removed before Fv measurement. These candidate values describe deviation from a predicted native Fv. The native-versus-crystal values above answer a different question.

### Benchmark interpretation

IgDesign has higher native HCDR3 recovery in the recorded pools. Both predictors place `ig_hcdr123_s069` close to their native-model geometry (HCDR3 0.712/0.587 Å), while `ig_hcdr123_s063` deviates more in both tracks (2.332/2.262 Å). The lowest whole-Fv deviation belongs to `ig_hcdr3_s002` for Boltz2 (0.371 Å) and `ig_hcdr3_s031` for ESMFold (0.139 Å). Sequence recovery and geometric consistency are separate endpoints; neither measures binding affinity.

### Figures

![Calculated benchmark results](figures/results_comparison.png)

Left: mean and maximum HCDR3 AAR (0–1, higher) in the saved generation pools, including the separate IgDesign 1-shot samples. Right: all six candidates’ Cα Fv deviation (Å, lower) from the corresponding Boltz2 or ESMFold native prediction.

![Completed workflow and evaluation steps](figures/workflow_results.png)

Two generation runs produce 200 AntiBMPNN and 202 IgDesign sequences. A shared panel of two AntiBMPNN designs, four IgDesign designs and one native control is evaluated by both predictors, giving 14 accepted models.

### Saved evidence

- `run_001_antibmpnn_matched`: [metrics](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/metrics.csv), [shortlist](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/shortlist.csv), [report](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/scientific_report.md).
- `run_002_igdesign_reconstruction`: [metrics](../../../../results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/metrics.csv), [shortlist](../../../../results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/shortlist.csv), [report](../../../../results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/scientific_report.md).

[Published reference and metric definitions](../../../definitions/task_013_c5_igdesign_cdr_redesign/reference.md).

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 26 rows</summary>


Records: `run_001_antibmpnn_matched`.


[benchmark_comparison.csv](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/benchmark_comparison.csv). Byte-identical copies are displayed once.


| endpoint | comparator | hcdr1 | hcdr2 | hcdr3 | hcdr123 | fv | sample_scope |
|---|---|---|---|---|---|---|---|
| native Boltz2 vs crystal 5I5K scRMSD (A) | Released positive-control ABB3; different predictor/evaluation protocol | 1.0482 | 1.1395 | 1.7256 | 1.4351 | 1.161 | native unmodified reference Fv, framework-aligned CA |
| native ESMFold vs crystal 5I5K scRMSD (A) | released positive-control ESMFold released row (A) | 1.0146 | 1.0029 | 2.2404 | 1.7187 | 1.2664 | native unmodified reference Fv, framework-aligned CA |
| released reference ABB2 scRMSD (A) | published CSV row | 1.1479 | 1.0812 | 2.2289 | 1.7452 | 1.295 | released positive control |
| released reference ABB3 scRMSD (A) | published CSV row | 1.3176 | 1.1441 | 2.3998 | 1.8901 | 1.3017 | released positive control |
| released reference ABB3-LM scRMSD (A) | published CSV row | 1.2023 | 1.1968 | 1.8354 | 1.5403 | 1.2441 | released positive control |
| released reference ESMFold scRMSD (A) | published CSV row | 0.8494 | 1.0668 | 1.662 | 1.3477 | 1.2044 | released positive control |
| ab_hcdr123_s065 Boltz2 scRMSD vs Boltz2-native (A) | same-predictor native model | 0.497 | 0.363 | 2.718 | 1.917 | 0.777 | hcdr123 pool, aar_sum 1.775 |
| ab_hcdr123_s065 ESMFold scRMSD vs ESMFold-native (A) | same-predictor native model | 0.481 | 0.246 | 1.235 | 0.902 | 0.356 | hcdr123 pool, aar_sum 1.775 |
| ab_hcdr3only_s045 Boltz2 scRMSD vs Boltz2-native (A) | same-predictor native model | 0.192 | 0.19 | 1.419 | 0.997 | 0.441 | hcdr3only pool, aar_sum 2.4 |
| ab_hcdr3only_s045 ESMFold scRMSD vs ESMFold-native (A) | same-predictor native model | 0.06 | 0.061 | 0.841 | 0.587 | 0.221 | hcdr3only pool, aar_sum 2.4 |
| ig_hcdr123_s069 Boltz2 scRMSD vs Boltz2-native (A) | same-predictor native model | 0.397 | 0.204 | 0.712 | 0.545 | 0.374 | hcdr123 pool, aar_sum 2.1667 |
| ig_hcdr123_s069 ESMFold scRMSD vs ESMFold-native (A) | same-predictor native model | 0.437 | 0.211 | 0.587 | 0.477 | 0.204 | hcdr123 pool, aar_sum 2.1667 |
| ig_hcdr123_s063 Boltz2 scRMSD vs Boltz2-native (A) | same-predictor native model | 0.193 | 0.163 | 2.332 | 1.628 | 0.631 | hcdr123 pool, aar_sum 2.1583 |
| ig_hcdr123_s063 ESMFold scRMSD vs ESMFold-native (A) | same-predictor native model | 0.26 | 0.24 | 2.262 | 1.584 | 0.594 | hcdr123 pool, aar_sum 2.1583 |
| ig_hcdr3_s002 Boltz2 scRMSD vs Boltz2-native (A) | same-predictor native model | 0.267 | 0.218 | 1.021 | 0.732 | 0.371 | hcdr3 pool, aar_sum 2.6667 |
| ig_hcdr3_s002 ESMFold scRMSD vs ESMFold-native (A) | same-predictor native model | 0.231 | 0.173 | 0.525 | 0.394 | 0.162 | hcdr3 pool, aar_sum 2.6667 |
| ig_hcdr3_s031 Boltz2 scRMSD vs Boltz2-native (A) | same-predictor native model | 0.494 | 0.48 | 1.083 | 0.831 | 0.437 | hcdr3 pool, aar_sum 2.6667 |
| ig_hcdr3_s031 ESMFold scRMSD vs ESMFold-native (A) | same-predictor native model | 0.172 | 0.2 | 0.362 | 0.285 | 0.139 | hcdr3 pool, aar_sum 2.6667 |
| run_002 IgDesign HCDR3 1-shot AAR (fraction) | released HCDR3-only IF row mean 0.4828/max 0.5333 |  |  |  |  |  | n=1; mean 0.4667, max 0.4667, full recoveries 0 |
| run_002 IgDesign HCDR3 best-of-100 AAR (fraction) | released HCDR3-only IF row mean 0.4828/max 0.5333 |  |  |  |  |  | n=100; mean 0.5193, max 0.6667, full recoveries 0 |
| run_002 IgDesign HCDR123 1-shot HCDR3 AAR (fraction) | released HCDR123 IF row mean 0.4776/max 0.5333 |  |  |  |  |  | n=1; mean 0.5333, max 0.5333, full recoveries 0 |
| run_002 IgDesign HCDR123 best-of-100 HCDR3 AAR (fraction) | released HCDR123 IF row mean 0.4776/max 0.5333 |  |  |  |  |  | n=100; mean 0.516, max 0.6667, full recoveries 0 |
| run_002 IgDesign HCDR123 best-of-100 HCDR1 AAR (fraction) | released HCDR123 IF row 0.6250 |  |  |  |  |  | n=100; mean 0.645, max 0.75, full recoveries 0 |
| run_002 IgDesign HCDR123 best-of-100 HCDR2 AAR (fraction) | released HCDR123 IF row 0.7500 |  |  |  |  |  | n=100; mean 0.725, max 0.875, full recoveries 0 |
| run_001 AntiBMPNN HCDR3-only HCDR3 AAR AAR (fraction) | released HCDR3-only IF row mean 0.4828 |  |  |  |  |  | n=100; mean 0.2827, max 0.4, full recoveries 0 |
| run_001 AntiBMPNN HCDR123 HCDR3 AAR AAR (fraction) | released HCDR123 IF row mean 0.4776 |  |  |  |  |  | n=100; mean 0.282, max 0.4, full recoveries 0 |


</details>

<details>
<summary>Table 2: scientific table — 14 rows</summary>


Records: `run_002_igdesign_reconstruction`.


[benchmark_comparison.csv](../../../../results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/benchmark_comparison.csv). Byte-identical copies are displayed once.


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
