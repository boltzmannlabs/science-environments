# Task 8: Agent Scientist vs reference — egfr scfv design

Task **8** · 2 Agent Scientist and 1 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_008_egfr_scfv_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_antibmpnn_matched | Agent Scientist | completed | scientific record | [run](../../../../runs/task_008_egfr_scfv_design/run_001_antibmpnn_matched/run.json) · [config](../../../../config/tasks/task_008_egfr_scfv_design/run_001_antibmpnn_matched.json) · [results](../../../../results/task_008_egfr_scfv_design/run_001_antibmpnn_matched/REPORT.md) |
| run_002_esmfold_proteinmpnn_evaluation | Agent Scientist | completed | scientific record | [run](../../../../runs/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/run.json) · [config](../../../../config/tasks/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation.json) · [results](../../../../results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/REPORT.md) |
| run_004_antibmpnn_boltz2_normal_20261114 | Agent Scientist | partial | chat: task8_1 | [run](../../../../runs/task_008_egfr_scfv_design/run_004_antibmpnn_boltz2_normal_20261114/run.json) · [config](../../../../config/tasks/task_008_egfr_scfv_design/run_004_antibmpnn_boltz2_normal_20261114.json) · [results](../../../../results/task_008_egfr_scfv_design/run_004_antibmpnn_boltz2_normal_20261114/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## EGFR: benchmark comparison


Six CDR redesigns were evaluated against the same cetuximab scFv control. `cet_008_r1_s15` had the highest candidate Boltz2 ipTM (0.8549), below the matched reference (0.9065). `cet_008_r1_s18` had the lowest candidate ProteinMPNN score on its own ESMFold backbone (1.4510; reference 1.4692).

### Completed workflows

| Completed run | Method and scope | Saved output |
| --- | --- | --- |
| `run_001_antibmpnn_matched` | AntiBMPNN CDR redesign; matched Boltz2 scFv–EGFR prediction | 20 generated sequences → 6 selected candidates + reference |
| `run_002_esmfold_proteinmpnn_evaluation` | ESMFold and ProteinMPNN score-only evaluation | The same 6 candidates + reference; 7 single-chain predictions |

The second run evaluates the first run's candidates; it does not add a new design pool. Each matched complex prediction uses the same prepared EGFR construct and prediction settings.

### Calculated results

| Entity | Boltz2 ipTM ↑ | Boltz2 pTM ↑ | ESMFold mean pLDDT ↑ | ProteinMPNN NLL ↓ |
| --- | --- | --- | --- | --- |
| `reference` | 0.9065 | 0.8413 | 85.40 | 1.4692 |
| `cet_008_r1_s02` | 0.6115 | 0.7595 | 85.84 | 1.4718 |
| `cet_008_r1_s06` | 0.7508 | 0.8029 | 85.07 | 1.5384 |
| `cet_008_r1_s08` | 0.6351 | 0.7221 | 85.33 | 1.5123 |
| `cet_008_r1_s14` | 0.7602 | 0.7836 | 85.58 | 1.5124 |
| `cet_008_r1_s15` | 0.8549 | 0.8575 | 85.59 | 1.5138 |
| `cet_008_r1_s18` | 0.7989 | 0.8344 | 85.45 | 1.4510 |

ipTM and pTM use a 0–1 scale. ESMFold pLDDT uses a 0–100 scale over the complete 241-residue scFv. ProteinMPNN scores each submitted sequence on its own ESMFold backbone, without redesign; these values combine sequence and backbone differences.

### Benchmark interpretation

Candidate ESMFold confidence spans 85.07–85.84, compared with 85.40 for the matched reference. Candidate own-backbone ProteinMPNN scores span 1.4510–1.5384. The catalog snapshot reports whole-structure pLDDT of 82.3986–83.7115 and original-sequence ProteinMPNN scores of 1.4344–1.4958. Those ranges provide external context; the saved catalog prediction settings were not reproduced exactly. Catalog redesigned-sequence scores are a different endpoint.

All six candidates score below the matched reference on complex ipTM. Increased single-chain confidence or a lower sequence likelihood score therefore does not establish improved EGFR binding. These are computational evaluations; candidate affinity was not measured.

### Figures

![Calculated benchmark results](figures/results_comparison.png)

Calculated results for all six candidates and the matched reference: complex ipTM (0–1, higher), whole-scFv ESMFold pLDDT (0–100, higher), and ProteinMPNN own-backbone negative log likelihood (lower).

![Completed workflow and evaluation steps](figures/workflow_results.png)

Two completed runs: experimental-complex preparation → 20 AntiBMPNN designs → six selected candidates → matched Boltz2 complex evaluation; the same seven sequences then receive ESMFold and ProteinMPNN evaluation.

### Saved evidence

- `run_001_antibmpnn_matched`: [metrics](../../../../results/task_008_egfr_scfv_design/run_001_antibmpnn_matched/metrics.csv), [shortlist](../../../../results/task_008_egfr_scfv_design/run_001_antibmpnn_matched/shortlist.csv), [report](../../../../results/task_008_egfr_scfv_design/run_001_antibmpnn_matched/scientific_report.md).
- `run_002_esmfold_proteinmpnn_evaluation`: [metrics](../../../../results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/metrics.csv), [shortlist](../../../../results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/shortlist.csv), [report](../../../../results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/scientific_report.md).

[Published reference and metric definitions](../../../definitions/task_008_egfr_scfv_design/reference.md).

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 5 rows</summary>


Records: `run_001_antibmpnn_matched`.


[benchmark_comparison.csv](../../../../results/task_008_egfr_scfv_design/run_001_antibmpnn_matched/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | reference_experimental | reference_boltz2 | best_candidate_boltz2 |
|---|---|---|---|
| binding_affinity_KD_M | 6.6e-9 (ProteinBase vast-bear-marble, Strong) | n/a (predicted ipTM only) | n/a |
| iptm | n/a | 0.9065271615982056 | 0.8548718690872192 |
| confidence | n/a | 0.9153591990470886 | 0.900765061378479 |
| cdr_recovery_vs_reference | 1.0 | 1.0 | 0.72 |
| framework_preserved | yes (experimental) | yes | yes |


</details>

<details>
<summary>Table 2: scientific table — 3 rows</summary>


Records: `run_002_esmfold_proteinmpnn_evaluation`.


[benchmark_comparison.csv](../../../../results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | reference | best_candidate |
|---|---|---|
| esmfold_mean_plddt | 85.4 | 85.84 (cet_008_r1_s02) |
| mpnn_score_own_backbone(lower_better) | 1.4692 | 1.451 (cet_008_r1_s18) |
| experimental_KD_reference | 6.6e-9 M (ProteinBase vast-bear-marble, Strong) | not measured |


</details>


[Evaluation guide](../../README.md).
