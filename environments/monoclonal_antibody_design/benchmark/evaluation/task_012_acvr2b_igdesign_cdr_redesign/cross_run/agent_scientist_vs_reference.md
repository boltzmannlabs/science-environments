# Task 12: Agent Scientist vs reference — acvr2b igdesign cdr redesign

Task **12** · 1 Agent Scientist and 2 specialist scientific records · 2 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_012_acvr2b_igdesign_cdr_redesign/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_igdesign_hcdr_redesign | Agent Scientist | completed | scientific record | [run](../../../../runs/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_hcdr_redesign/run.json) · [config](../../../../config/tasks/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_hcdr_redesign.json) · [results](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_hcdr_redesign/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## ACVR2B / Bimagrumab — workflow comparison


Twenty selected candidates were assessed from 200 generated samples and 133 unique designs. The comparison uses the same AlphaFold2-Multimer v3 procedure for the native Bimagrumab control and the candidates. **T12-C008** (HCDR3-only) leads HCDR2, HCDR3, HCDR123 and Fv scRMSD, and **T12-C011** (HCDR123) is the best three-CDR redesign.

### Completed workflow

| Run | Generator | Generated / unique | Evaluated |
| --- | --- | --- | --- |
| run_001_igdesign_hcdr_redesign | IgDesign (ACVR2B-holdout + ProteinMPNN) | 200 / 133 | 20 candidates + native control |

### Candidate comparison against the matched control

Bold scores are favorable to the control in that column. Values are C-alpha scRMSD (A) after whole-Fv Kabsch alignment onto 5NGV; lower is better.

| Candidate | HCDR1 | HCDR2 | HCDR3 | HCDR123 | Fv |
| --- | ---: | ---: | ---: | ---: | ---: |
| REFERENCE | **0.2347** | 0.6304 | 0.3705 | 0.4434 | 1.2140 |
| T12-C008 | 0.2601 | 0.5014 | **0.3387** | **0.3803** | **1.1399** |
| T12-C007 | 0.2968 | **0.4800** | 0.3405 | 0.3805 | 1.1999 |
| T12-C001 | 0.2466 | 0.5052 | 0.3585 | 0.3849 | 1.2033 |
| T12-C011 | 0.2430 | 0.5191 | 0.3506 | 0.3879 | 1.2199 |
| T12-C017 | 0.2428 | 0.5077 | 0.3681 | 0.3883 | 1.1901 |

The saved shortlist retains these top five, ranked by HCDR123 scRMSD; the complete twenty-candidate run is archived separately. Across all twenty evaluated candidates, seventeen beat the native HCDR123 scRMSD (0.4434 A), with Fv scRMSD spanning 1.13–1.24 A (native 1.2140 A).

### Metric leaders

| Criterion | Candidate | Candidate value | Control value | Candidate − control |
| --- | --- | ---: | ---: | ---: |
| HCDR123 scRMSD | **T12-C008** | 0.3803 | 0.4434 | **−0.0631** |
| Best HCDR123-scope redesign | **T12-C011** | 0.3879 | 0.4434 | **−0.0555** |
| Fv scRMSD | **T12-C008** | 1.1399 | 1.2140 | **−0.0741** |

Native-recovery AAR (executed; 1-shot / best-of-100 / mean over 100): HCDR3-only HCDR3 0.875 / 0.875 / 0.750; HCDR123 HCDR1 0.750 / 1.000 / 0.897, HCDR2 0.750 / 0.875 / 0.703, HCDR3 0.750 / 1.000 / 0.757.

### Benchmark interpretation

The published benchmark reports native-reference scRMSD for ABB2, ABB3, ABB3-LM and ESMFold. Those use different structure predictors than the executed AlphaFold2-Multimer v3 and are retained side-by-side, not as a like-for-like comparison. The highlighted gains are therefore gains against the **predicted native Bimagrumab control** under the same predictor. The like-for-like comparison is candidate versus native within the executed predictor.

### Results figures

![Calculated candidate and workflow comparison](figures/results_comparison.png)

**Results chart.** The panels compare candidate HCDR123 and Fv C-alpha scRMSD against the executed native control and the published benchmark rows, and report native-recovery AAR by CDR. Dashed lines mark the executed native control.

![Executed workflow steps](figures/workflow_results.png)

**Workflow diagram.** The diagram connects input preparation, IgDesign generation, deduplication and selection, matched AlphaFold2-Multimer v3 prediction and the final scRMSD/AAR evaluation into the task_12 shortlist.

### Saved evidence

[run_001_igdesign_hcdr_redesign: metrics](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_hcdr_redesign/metrics.csv) · [run_001_igdesign_hcdr_redesign: shortlist](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_hcdr_redesign/shortlist.csv) · [run_001_igdesign_hcdr_redesign: report](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_hcdr_redesign/scientific_report.md). [Published reference](../../../definitions/task_012_acvr2b_igdesign_cdr_redesign/reference.md).

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 45 rows</summary>


Records: `run_001_igdesign_hcdr_redesign`.


[benchmark_comparison.csv](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_hcdr_redesign/benchmark_comparison.csv). Byte-identical copies are displayed once.


| record_type | record_id | metric | value | scope | source |
|---|---|---|---|---|---|
| published_reference | ABB2 | scRMSD_HCDR1 | 0.3593 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB2) |
| published_reference | ABB2 | scRMSD_HCDR2 | 0.3204 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB2) |
| published_reference | ABB2 | scRMSD_HCDR3 | 0.2988 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB2) |
| published_reference | ABB2 | scRMSD_HCDR123 | 0.3271 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB2) |
| published_reference | ABB2 | scRMSD_Fv | 0.4350 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB2) |
| published_reference | ABB3 | scRMSD_HCDR1 | 0.3690 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3) |
| published_reference | ABB3 | scRMSD_HCDR2 | 0.6996 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3) |
| published_reference | ABB3 | scRMSD_HCDR3 | 0.8772 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3) |
| published_reference | ABB3 | scRMSD_HCDR123 | 0.6819 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3) |
| published_reference | ABB3 | scRMSD_Fv | 0.7242 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3) |
| published_reference | ABB3-LM | scRMSD_HCDR1 | 0.4611 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3-LM) |
| published_reference | ABB3-LM | scRMSD_HCDR2 | 0.6991 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3-LM) |
| published_reference | ABB3-LM | scRMSD_HCDR3 | 0.6228 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3-LM) |
| published_reference | ABB3-LM | scRMSD_HCDR123 | 0.6026 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3-LM) |
| published_reference | ABB3-LM | scRMSD_Fv | 0.9211 | native Bimagrumab reference | IgDesign released benchmark CSV (ABB3-LM) |
| executed | REFERENCE | scRMSD_HCDR1 | 0.2347 | native Bimagrumab reference | AlphaFold2-Multimer v3 (this run) |
| executed | REFERENCE | scRMSD_HCDR2 | 0.6304 | native Bimagrumab reference | AlphaFold2-Multimer v3 (this run) |
| executed | REFERENCE | scRMSD_HCDR3 | 0.3705 | native Bimagrumab reference | AlphaFold2-Multimer v3 (this run) |
| executed | REFERENCE | scRMSD_HCDR123 | 0.4434 | native Bimagrumab reference | AlphaFold2-Multimer v3 (this run) |
| executed | REFERENCE | scRMSD_Fv_whole | 1.2140 | native Bimagrumab reference | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C001 | scRMSD_HCDR1 | 0.2466 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C001 | scRMSD_HCDR2 | 0.5052 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C001 | scRMSD_HCDR3 | 0.3585 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C001 | scRMSD_HCDR123 | 0.3849 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C001 | scRMSD_Fv_whole | 1.2033 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C007 | scRMSD_HCDR1 | 0.2968 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C007 | scRMSD_HCDR2 | 0.4800 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C007 | scRMSD_HCDR3 | 0.3405 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C007 | scRMSD_HCDR123 | 0.3805 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C007 | scRMSD_Fv_whole | 1.1999 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C008 | scRMSD_HCDR1 | 0.2601 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C008 | scRMSD_HCDR2 | 0.5014 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C008 | scRMSD_HCDR3 | 0.3387 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C008 | scRMSD_HCDR123 | 0.3803 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C008 | scRMSD_Fv_whole | 1.1399 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C011 | scRMSD_HCDR1 | 0.2430 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C011 | scRMSD_HCDR2 | 0.5191 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C011 | scRMSD_HCDR3 | 0.3506 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C011 | scRMSD_HCDR123 | 0.3879 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C011 | scRMSD_Fv_whole | 1.2199 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C017 | scRMSD_HCDR1 | 0.2428 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C017 | scRMSD_HCDR2 | 0.5077 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C017 | scRMSD_HCDR3 | 0.3681 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C017 | scRMSD_HCDR123 | 0.3883 | designed candidate | AlphaFold2-Multimer v3 (this run) |
| executed | T12-C017 | scRMSD_Fv_whole | 1.1901 | designed candidate | AlphaFold2-Multimer v3 (this run) |


</details>


[Evaluation guide](../../README.md).
