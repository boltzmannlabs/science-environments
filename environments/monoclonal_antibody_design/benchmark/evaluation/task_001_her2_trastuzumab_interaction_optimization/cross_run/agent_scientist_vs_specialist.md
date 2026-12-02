# Task 1: Agent Scientist vs antibody specialist — her2 trastuzumab interaction optimization

Task **1** · 1 Agent Scientist and 2 specialist scientific records · 5 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

[Published reference and metric definitions](../../../definitions/task_001_her2_trastuzumab_interaction_optimization/reference.md).

## Specialist result highlight

**T001-D-008**: Mean PRODIGY predicted dG **-9.3** versus matched control -8.55 kcal/mol — **8.77% favorable score change**. Full-ECD Boltz2 trimer; same pair-wise PRODIGY scorer. Predicted energy endpoint.

## All scientific runs

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_antibmpnn_matched | Agent Scientist | completed | scientific record | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/REPORT.md) |
| run_002_igdesign_codesign | specialist | completed | scientific record | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/REPORT.md) |
| run_003_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_003_specialist_20261130/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_003_specialist_20261130.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_003_specialist_20261130/REPORT.md) |

## Linked chat evidence

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_004_antibmpnn_agcdr_igdesign_normal_20261114 | Agent Scientist | partial | chat: task1_1 | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_004_antibmpnn_agcdr_igdesign_normal_20261114/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_004_antibmpnn_agcdr_igdesign_normal_20261114.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_004_antibmpnn_agcdr_igdesign_normal_20261114/REPORT.md) |
| run_005_antigen_readiness_specialist_20261119 | specialist | partial | chat: task1_subagent_previous_20261119_061149 | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_005_antigen_readiness_specialist_20261119/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_005_antigen_readiness_specialist_20261119.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_005_antigen_readiness_specialist_20261119/REPORT.md) |
| run_006_antibmpnn_protenix_specialist_20261119 | specialist | partial | chat: task1_1_subagent | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_006_antibmpnn_protenix_specialist_20261119/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_006_antibmpnn_protenix_specialist_20261119.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_006_antibmpnn_protenix_specialist_20261119/REPORT.md) |
| run_007_boltz2_readiness_specialist_20261120 | specialist | partial | chat: task1_1_subagent_v2 | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_007_boltz2_readiness_specialist_20261120/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_007_boltz2_readiness_specialist_20261120.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_007_boltz2_readiness_specialist_20261120/REPORT.md) |
| run_008_igdesign_boltz2_specialist_20261123 | specialist | partial | chat: task1_subagent | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_008_igdesign_boltz2_specialist_20261123/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_008_igdesign_boltz2_specialist_20261123.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_008_igdesign_boltz2_specialist_20261123/REPORT.md) |

## How to read the comparison

Use the two reference reports above for candidate tables, score direction, matched controls and complete workflow coverage. Agent modes are shown side by side; their differing workflows, budgets and evaluators do not constitute a controlled delegation experiment.

## Detailed workflow comparison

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


### run_002_igdesign_codesign — igdesign co-design on the fixed complex (2026-11-24)

Eight paired candidates (T001-D-001…008, igdesign LM inverse folding, 8–10 CDR mutations each inside mask (a)) were evaluated against the unmodified reference in one matched local-Boltz2 **trimer** lane (seed 20261123; identical YAML/flags; the lane was qualified reference-first with epitope recall 1.000 — replacing run_001's half-chain dimer records). 7/8 candidates pass the frozen retention gate; T001-D-003 is excluded on clashes.

| Candidate | Mut | Mean Prodigy dG ↓ | ΔdG vs ref | Mean pair ipTM ↑ | recall_A | Pairs | Clashes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| REFERENCE | 0 | −8.55 | — | 0.541 | 1.000 | 0.950 | 1 |
| T001-D-008 | 8 | **−9.30** | **−0.75** | 0.480 | 1.000 | 0.800 | 2 |
| T001-D-001 | 8 | −9.10 | −0.55 | **0.702** | 1.000 | 0.875 | 2 |
| T001-D-004 | 8 | −9.00 | −0.45 | 0.662 | 1.000 | 0.850 | **0** |
| T001-D-006 | 7 | −8.95 | −0.40 | 0.645 | 1.000 | 0.850 | 2 |
| T001-D-007 | 8 | −8.65 | −0.10 | 0.630 | 1.000 | 0.925 | 3 |
| T001-D-005 | 10 | −8.50 | +0.05 | 0.588 | 1.000 | 0.900 | 3 |
| T001-D-002 | 8 | −8.30 | +0.25 | 0.499 | 0.895 | 0.725 | 3 |
| T001-D-003 | 9 | −8.45 | +0.10 | 0.453 | 0.895 | 0.775 | 4 (gate fail) |

Rank key (frozen pre-scoring): mean Prodigy dG of the VH-HER2/VL-HER2 records ascending; tie-break higher mean pair ipTM. Reference VH/VL dG −9.0/−8.1.

Comparability: all values are within-protocol comparisons against the matched predicted reference (R1 rows in this run's `benchmark_comparison.csv`). The published Ab-SELDON REF15 REU endpoints remain **non-comparable** (different score family, reduced 122-aa construct) and appear only as source-reported control rows (R2); run_001 values are retained as historical context (R4) with the half-chain-dimer caveat. Disclosed confound: de novo single-sequence predictions carry pose RMSDs (12–77 Å) and construct-varying HER2 global fold; retention is gated on distance-derived contact sets, not RMSD. Not run this pass: Stability-Binding DDG (sign control unresolved), humanness (unresolved), Mol_Probity/tm_align.

Evidence: [run_002 metrics](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/her2_results/metrics.json) · [run_002 shortlist](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/her2_results/shortlist.csv) · [run_002 report](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/her2_results/report.md).

[Evaluation guide](../../README.md).
