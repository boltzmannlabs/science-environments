# Task 1: Agent Scientist vs reference — her2 trastuzumab interaction optimization

Task **1** · 1 Agent Scientist and 2 specialist scientific records · 5 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_001_her2_trastuzumab_interaction_optimization/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_antibmpnn_matched | Agent Scientist | completed | scientific record | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/REPORT.md) |
| run_004_antibmpnn_agcdr_igdesign_normal_20261114 | Agent Scientist | partial | chat: task1_1 | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_004_antibmpnn_agcdr_igdesign_normal_20261114/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_004_antibmpnn_agcdr_igdesign_normal_20261114.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_004_antibmpnn_agcdr_igdesign_normal_20261114/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## HER2 / trastuzumab — workflow comparison


Eight selected paired candidates were assessed from 40 generated samples and 38 unique designs. The comparison uses the same recorded Boltz2 and Prodigy procedures for the trastuzumab control and candidates; VH and VL are separate prediction records. **T001-C008** leads VL interface confidence, **T001-C006** leads VH predicted energy, and **T001-C007** leads VL predicted energy.

### Completed workflow

| Run | Generator | Generated / unique | Evaluated |
| --- | --- | --- | --- |
| run_001_antibmpnn_matched | AntiBMPNN | 40 / 38 | 8 candidates + control |

### Candidate comparison against the matched control

Bold scores are favorable to the control in that column. Confidence is on a 0–1 scale; energy is predicted kcal/mol.

| Candidate | VH ipTM ↑ | VL ipTM ↑ | VH ΔG ↓ | VL ΔG ↓ | Residue-ID overlap | Clashes |
| --- | --- | --- | --- | --- | --- | --- |
| REFERENCE | 0.2200 | 0.3400 | -10.2 | -8.7 | 0.0% | 0 |
| T001-C001 | **0.2510** | **0.7010** | -10.2 | -8.7 | 0.0% | 1 |
| T001-C002 | 0.1480 | **0.7920** | **-11.2** | **-9.5** | 6.2% | 3 |
| T001-C003 | 0.1800 | **0.7530** | **-10.3** | -8.7 | 6.2% | 1 |
| T001-C004 | 0.1730 | **0.7380** | -8.9 | **-9.7** | 0.0% | 0 |
| T001-C005 | **0.3480** | **0.7970** | -8.0 | **-9.6** | 0.0% | 1 |
| T001-C006 | **0.3630** | **0.7810** | **-11.4** | **-9.5** | 0.0% | 0 |
| T001-C007 | 0.1950 | **0.5690** | -10.2 | **-10.1** | 6.2% | 3 |
| T001-C008 | **0.2540** | **0.8080** | **-10.6** | **-9.6** | 6.2% | 1 |

The overlap score compares the stored residue identifiers from the predicted interface and the 1N8Z crystal contact set.

### Metric leaders

| Criterion | Candidate | Candidate value | Control value | Candidate − control |
| --- | --- | --- | --- | --- |
| VH predicted energy | **T001-C006** | -11.400 | -10.200 | **-1.200** |
| VL predicted energy | **T001-C007** | -10.100 | -8.700 | **-1.400** |
| VL interface confidence | **T001-C008** | 0.808 | 0.340 | **+0.468** |

The saved shortlist places **T001-C005** first; that original selection is retained separately from these retrospective metric leaders. C008 combines VL ipTM **0.808** with VL ΔG **−9.6 kcal/mol**, while C006 combines VH ΔG **−11.4 kcal/mol** with zero counted clashes. C007 has VL ΔG **−10.1 kcal/mol** and three clashes, illustrating the tradeoff between energy and geometry.

### Benchmark interpretation

The published reference reports Rosetta REF15 optimization endpoints in REU. The tables here report matched local confidence, Prodigy energy and contact calculations in their own definitions. The highlighted gains are therefore gains against the **predicted trastuzumab control**. Residue-ID overlap remains 0–6.2% across the evaluated candidates, which provides useful context alongside the favorable scores.

### Results figures

![Calculated candidate and workflow comparison](figures/results_comparison.png)

**Results chart.** The panels compare candidate VL interface confidence and predicted VH/VL energies with the same predicted trastuzumab control. Dashed lines mark that control; stars identify the best observed value in each panel. VH and VL remain separate prediction records.

![Executed workflow steps](figures/workflow_results.png)

**Workflow diagram.** The diagram connects input preparation, AntiBMPNN generation, candidate selection, matched prediction and the final confidence, contact and geometry calculations.

### Saved evidence

[run_001_antibmpnn_matched: metrics](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/metrics.csv) · [run_001_antibmpnn_matched: shortlist](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/shortlist.csv) · [run_001_antibmpnn_matched: report](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/scientific_report.md). [Published reference](../../../definitions/task_001_her2_trastuzumab_interaction_optimization/reference.md).

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 22 rows</summary>


Records: `run_001_antibmpnn_matched`.


[benchmark_comparison.csv](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/benchmark_comparison.csv). Byte-identical copies are displayed once.


| record_type | record_id | metric | value | scope | source |
|---|---|---|---|---|---|
| published_reference | trastuzumab_initial_REF15_div6 | REF15 | -49.6996 | Ab-SELDON diversity run 6 initial (per-run log) | JCIM 2026 10.1021/acs.jcim.5c01924 + Zenodo 15803983 |
| published_reference | trastuzumab_final_REF15_div6 | REF15 | -94.8663 | Ab-SELDON diversity run 6 final (best) | JCIM 2026 10.1021/acs.jcim.5c01924 + Zenodo 15803983 |
| published_reference | trastuzumab_final_REF15_ran4 | REF15 | -92.6947 | Ab-SELDON random run 4 final (best) | JCIM 2026 10.1021/acs.jcim.5c01924 + Zenodo 15803983 |
| published_reference | published_candidate_level_iptm_plddt_pae_pdockq | iptm/plddt/pae/pDockQ |  | not verified from released evidence (benchmark md line 33) -&gt; report unavailable | not_retrieved |
| individual_new_candidate | REFERENCE | prodigy_dG_VL_record | -8.7 | our Boltz2+Prodigy matched protocol | run_001 |
| individual_new_candidate | T001-C005 | prodigy_dG_VL_record | -9.6 | our Boltz2+Prodigy matched protocol | run_001 |
| individual_new_candidate | T001-C005 | iptm_VL_record | 0.797 | our Boltz2 prediction | run_001 |
| individual_new_candidate | T001-C004 | prodigy_dG_VL_record | -9.7 | our Boltz2+Prodigy matched protocol | run_001 |
| individual_new_candidate | T001-C004 | iptm_VL_record | 0.738 | our Boltz2 prediction | run_001 |
| individual_new_candidate | T001-C001 | prodigy_dG_VL_record | -8.7 | our Boltz2+Prodigy matched protocol | run_001 |
| individual_new_candidate | T001-C001 | iptm_VL_record | 0.701 | our Boltz2 prediction | run_001 |
| individual_new_candidate | T001-C003 | prodigy_dG_VL_record | -8.7 | our Boltz2+Prodigy matched protocol | run_001 |
| individual_new_candidate | T001-C003 | iptm_VL_record | 0.753 | our Boltz2 prediction | run_001 |
| individual_new_candidate | T001-C008 | prodigy_dG_VL_record | -9.6 | our Boltz2+Prodigy matched protocol | run_001 |
| individual_new_candidate | T001-C008 | iptm_VL_record | 0.808 | our Boltz2 prediction | run_001 |
| individual_new_candidate | T001-C007 | prodigy_dG_VL_record | -10.1 | our Boltz2+Prodigy matched protocol | run_001 |
| individual_new_candidate | T001-C007 | iptm_VL_record | 0.569 | our Boltz2 prediction | run_001 |
| individual_new_candidate | T001-C002 | prodigy_dG_VL_record | -9.5 | our Boltz2+Prodigy matched protocol | run_001 |
| individual_new_candidate | T001-C002 | iptm_VL_record | 0.792 | our Boltz2 prediction | run_001 |
| individual_new_candidate | T001-C006 | prodigy_dG_VL_record | -9.5 | our Boltz2+Prodigy matched protocol | run_001 |
| individual_new_candidate | T001-C006 | iptm_VL_record | 0.781 | our Boltz2 prediction | run_001 |
| comparison_verdict | REF15_vs_prodigy | protocol_compatibility | not_comparable | REF15 (Rosetta REU, design-protocol internal) vs Prodigy dG (empirical interfacial-contact model on predicted structure): different scores, structures and conditions | benchmark md evaluation-criteria rule |


</details>


[Evaluation guide](../../README.md).
