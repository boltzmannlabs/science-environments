# Task 13: Agent Scientist vs antibody specialist — c5 igdesign cdr redesign

Task **13** · 2 Agent Scientist and 2 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

[Published reference and metric definitions](../../../definitions/task_013_c5_igdesign_cdr_redesign/reference.md).

## Specialist result highlight

C5 candidate-to-predicted-native ESMFold Fv RMSD: ig123_s084 0.263 Å. Published native-to-crystal RMSD is a different endpoint.

## All scientific runs

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_antibmpnn_matched | Agent Scientist | completed | scientific record | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/REPORT.md) |
| run_001_subagent_20261128T051639Z | specialist | completed | scientific record | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/REPORT.md) |
| run_002_igdesign_reconstruction | Agent Scientist | completed | scientific record | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/REPORT.md) |
| run_003_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_003_specialist_20261130/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_003_specialist_20261130.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_003_specialist_20261130/REPORT.md) |

## Linked chat evidence

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_004_antibmpnn_esmfold_normal_20261112 | Agent Scientist | partial | chat: task13 | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_004_antibmpnn_esmfold_normal_20261112/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_004_antibmpnn_esmfold_normal_20261112.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_004_antibmpnn_esmfold_normal_20261112/REPORT.md) |
| run_005_antibmpnn_igdesign_normal_20261116 | Agent Scientist | partial | chat: task13_1 | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_005_antibmpnn_igdesign_normal_20261116/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_005_antibmpnn_igdesign_normal_20261116.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_005_antibmpnn_igdesign_normal_20261116/REPORT.md) |
| run_006_igdesign_esmfold_specialist_20261128 | specialist | partial | chat: task13_subagent | [run](../../../../runs/task_013_c5_igdesign_cdr_redesign/run_006_igdesign_esmfold_specialist_20261128/run.json) · [config](../../../../config/tasks/task_013_c5_igdesign_cdr_redesign/run_006_igdesign_esmfold_specialist_20261128.json) · [results](../../../../results/task_013_c5_igdesign_cdr_redesign/run_006_igdesign_esmfold_specialist_20261128/REPORT.md) |

## How to read the comparison

Use the two reference reports above for candidate tables, score direction, matched controls and complete workflow coverage. Agent modes are shown side by side; their differing workflows, budgets and evaluators do not constitute a controlled delegation experiment.

## Detailed workflow comparison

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

[Evaluation guide](../../README.md).
