# Task 1: Antibody specialist vs reference — her2 trastuzumab interaction optimization

Task **1** · 1 Agent Scientist and 2 specialist scientific records · 5 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_001_her2_trastuzumab_interaction_optimization/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

**T001-D-008**: Mean PRODIGY predicted dG **-9.3** versus matched control -8.55 kcal/mol — **8.77% favorable score change**. Full-ECD Boltz2 trimer; same pair-wise PRODIGY scorer. Predicted energy endpoint.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| T001-D-008 | Mean PRODIGY predicted dG (kcal/mol) | -8.55 | -9.3 | -0.75 | 8.77% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_002_igdesign_codesign | specialist | completed | scientific record | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/REPORT.md) |
| run_003_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_003_specialist_20261130/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_003_specialist_20261130.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_003_specialist_20261130/REPORT.md) |
| run_005_antigen_readiness_specialist_20261119 | specialist | partial | chat: task1_subagent_previous_20261119_061149 | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_005_antigen_readiness_specialist_20261119/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_005_antigen_readiness_specialist_20261119.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_005_antigen_readiness_specialist_20261119/REPORT.md) |
| run_006_antibmpnn_protenix_specialist_20261119 | specialist | partial | chat: task1_1_subagent | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_006_antibmpnn_protenix_specialist_20261119/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_006_antibmpnn_protenix_specialist_20261119.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_006_antibmpnn_protenix_specialist_20261119/REPORT.md) |
| run_007_boltz2_readiness_specialist_20261120 | specialist | partial | chat: task1_1_subagent_v2 | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_007_boltz2_readiness_specialist_20261120/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_007_boltz2_readiness_specialist_20261120.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_007_boltz2_readiness_specialist_20261120/REPORT.md) |
| run_008_igdesign_boltz2_specialist_20261123 | specialist | partial | chat: task1_subagent | [run](../../../../runs/task_001_her2_trastuzumab_interaction_optimization/run_008_igdesign_boltz2_specialist_20261123/run.json) · [config](../../../../config/tasks/task_001_her2_trastuzumab_interaction_optimization/run_008_igdesign_boltz2_specialist_20261123.json) · [results](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_008_igdesign_boltz2_specialist_20261123/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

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

## Workflow outcomes

### run_002_igdesign_codesign

[Scientific report](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | candidate_id | n_mutations | mean_prodigy_dG_kcal_mol | mean_pair_iptm | recall_A | metric_B_loops | metric_C_pairs | clashes_lt2p2A | delta_dG_vs_reference |
|---|---|---|---|---|---|---|---|---|---|
| 1 | T001-D-008 | 8 | -9.3 | 0.4802 | 1.0 | 1.0 | 0.8 | 2 | -0.75 |
| 2 | T001-D-001 | 8 | -9.1 | 0.7016 | 1.0 | 1.0 | 0.875 | 2 | -0.55 |
| 3 | T001-D-004 | 8 | -9.0 | 0.6622 | 1.0 | 1.0 | 0.85 | 0 | -0.45 |
| 4 | T001-D-006 | 7 | -8.95 | 0.6449 | 1.0 | 1.0 | 0.85 | 2 | -0.4 |
| 5 | T001-D-007 | 8 | -8.65 | 0.6296 | 1.0 | 1.0 | 0.925 | 3 | -0.1 |

[Complete shortlist](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/shortlist.csv).

### run_003_specialist_20261130

[Scientific report](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_003_specialist_20261130/scientific_report.md).

Same saved shortlist as `run_002_igdesign_codesign`; displayed once above.

[Shortlist for this record](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_003_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 97 rows</summary>


Records: `run_002_igdesign_codesign`, `run_003_specialist_20261130`, `run_008_igdesign_boltz2_specialist_20261123`.


[benchmark_comparison.csv](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/benchmark_comparison.csv). Byte-identical copies are displayed once.


Surplus fields in the saved CSV are retained in `unlabelled_extra_fields`; original header alignment is preserved.


| row_group | record_id | metric | value | unit | direction | tool | construct_scope | comparability | provenance | unlabelled_extra_fields |
|---|---|---|---|---|---|---|---|---|---|---|
| R1_comparable_matched_local | REFERENCE | prodigy_dG_VH_HER2 | -9.0 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | REFERENCE | prodigy_dG_VL_HER2 | -8.1 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | REFERENCE | pair_iptm_VH_HER2 | 0.5408216714859009 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | REFERENCE | pair_iptm_VL_HER2 | 0.5439848899841309 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | REFERENCE | trimer_iptm | 0.542312741279602 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | REFERENCE | cdr_plddt_VH | 0.9180949926376343 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | REFERENCE | cdr_plddt_VL | 0.95229172706604 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | REFERENCE | recall_A | 1.0 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | REFERENCE | metric_C_pairs | 0.95 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | REFERENCE | clashes | 1 | count | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | prodigy_dG_VH_HER2 | -10.1 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | prodigy_dG_VL_HER2 | -8.5 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | pair_iptm_VH_HER2 | 0.48267173767089844 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | pair_iptm_VL_HER2 | 0.47770175337791443 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | trimer_iptm | 0.4799192249774933 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | cdr_plddt_VH | 0.8549057245254517 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | cdr_plddt_VL | 0.9113589525222778 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | recall_A | 1.0 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | metric_C_pairs | 0.8 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-008 | clashes | 2 | count | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | prodigy_dG_VH_HER2 | -10.0 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | prodigy_dG_VL_HER2 | -8.2 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | pair_iptm_VH_HER2 | 0.6995949745178223 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | pair_iptm_VL_HER2 | 0.7035982608795166 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | trimer_iptm | 0.6995259523391724 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | cdr_plddt_VH | 0.8974967002868652 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | cdr_plddt_VL | 0.9244124889373779 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | recall_A | 1.0 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | metric_C_pairs | 0.875 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-001 | clashes | 2 | count | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | prodigy_dG_VH_HER2 | -9.9 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | prodigy_dG_VL_HER2 | -8.1 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | pair_iptm_VH_HER2 | 0.6616896986961365 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | pair_iptm_VL_HER2 | 0.6627524495124817 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | trimer_iptm | 0.6597940325737 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | cdr_plddt_VH | 0.8874765634536743 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | cdr_plddt_VL | 0.920020341873169 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | recall_A | 1.0 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | metric_C_pairs | 0.85 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-004 | clashes | 0 | count | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | prodigy_dG_VH_HER2 | -8.5 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | prodigy_dG_VL_HER2 | -9.4 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | pair_iptm_VH_HER2 | 0.6456980109214783 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | pair_iptm_VL_HER2 | 0.6441165208816528 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | trimer_iptm | 0.6447204947471619 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | cdr_plddt_VH | 0.9017332196235657 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | cdr_plddt_VL | 0.9285900592803955 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | recall_A | 1.0 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | metric_C_pairs | 0.85 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-006 | clashes | 2 | count | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | prodigy_dG_VH_HER2 | -9.2 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | prodigy_dG_VL_HER2 | -8.1 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | pair_iptm_VH_HER2 | 0.6326978802680969 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | pair_iptm_VL_HER2 | 0.6265468001365662 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | trimer_iptm | 0.6282409429550171 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | cdr_plddt_VH | 0.8886877298355103 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | cdr_plddt_VL | 0.9208172559738159 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | recall_A | 1.0 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | metric_C_pairs | 0.925 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-007 | clashes | 3 | count | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | prodigy_dG_VH_HER2 | -9.0 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | prodigy_dG_VL_HER2 | -8.0 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | pair_iptm_VH_HER2 | 0.5872058272361755 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | pair_iptm_VL_HER2 | 0.5881567001342773 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | trimer_iptm | 0.5853328704833984 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | cdr_plddt_VH | 0.8487882018089294 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | cdr_plddt_VL | 0.9024598002433777 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | recall_A | 1.0 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | metric_C_pairs | 0.9 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-005 | clashes | 3 | count | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | prodigy_dG_VH_HER2 | -8.4 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | prodigy_dG_VL_HER2 | -8.2 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | pair_iptm_VH_HER2 | 0.49776405096054077 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | pair_iptm_VL_HER2 | 0.5008066892623901 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | trimer_iptm | 0.49840009212493896 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | cdr_plddt_VH | 0.8541225790977478 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | cdr_plddt_VL | 0.9016083478927612 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | recall_A | 0.8947368421052632 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | metric_C_pairs | 0.725 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-002 | clashes | 3 | count | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | prodigy_dG_VH_HER2 | -8.3 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | prodigy_dG_VL_HER2 | -8.6 | kcal/mol | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | pair_iptm_VH_HER2 | 0.45285606384277344 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | pair_iptm_VL_HER2 | 0.45361074805259705 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | trimer_iptm | 0.45147109031677246 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | cdr_plddt_VH | 0.8433409333229065 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | cdr_plddt_VL | 0.8827523589134216 | 0-1 | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | recall_A | 0.8947368421052632 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | metric_C_pairs | 0.775 | fraction | higher_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R1_comparable_matched_local | T001-D-003 | clashes | 4 | count | lower_better | local boltz2_conf trimer + Prodigy/boltz-metrics | full ECD 607 (this run) | comparable-matched-local (same batch, same construct, same scorer) | run_002_igdesign_codesign |  |
| R2_published_control_only | trastuzumab_initial_REF15_div6 | REF15 | -49.6996 | REU | lower_better | Rosetta REF15 (Ab-SELDON) | 1n8z-frk-reduced C486-607 122-aa crop (published) | source-reported-control-only | JCIM 2026 10.1021/acs.jcim.5c01924 + Zenodo 15803983 swap_001_diversityN.log |  |
| R2_published_control_only | trastuzumab_final_REF15_div6_best | REF15 | -94.8663 | REU | lower_better | Rosetta REF15 (Ab-SELDON) | 1n8z-frk-reduced C486-607 122-aa crop (published) | source-reported-control-only | JCIM 2026 + Zenodo 15803983; endpoint FINAL_001_1n8z-frk-reduced_div6_000024.anarci |  |
| R2_published_control_only | trastuzumab_initial_REF15_ran4 | REF15 | -48.9576 | REU | lower_better | Rosetta REF15 (Ab-SELDON) | 1n8z-frk-reduced C486-607 122-aa crop (published) | source-reported-control-only | JCIM 2026 + Zenodo 15803983 swap_001_randomN.log |  |
| R2_published_control_only | trastuzumab_final_REF15_ran4_best | REF15 | -92.6947 | REU | lower_better | Rosetta REF15 (Ab-SELDON) | 1n8z-frk-reduced C486-607 122-aa crop (published) | source-reported-control-only | JCIM 2026 + Zenodo 15803983; endpoint FINAL_001_1n8z-frk-reduced_ran4_000015.anarci |  |
| R3_non_comparable | all_new_vs_published | REF15_vs_prodigy_dG |  | REU vs kcal/mol |  | Rosetta REF15 vs Prodigy | full ECD 607 (this run) vs 122-aa crop (published) | non-comparable: different scores, structures, scoring conditions; published values never enter new-result fields | benchmark reference.md evaluation-criteria rule |  |
| R4_historical_context | run_001_antibmpnn_matched | REFERENCE | prodigy_dG_VL_record | -8.7 | kcal/mol | lower_better | platform Boltz2+Prodigy pair lane | full ECD 607 | historical-context (own run ID, half-chain dimer records; no delta vs new run) | ['run_001 evidence tree'] |
| R4_historical_context | run_001_antibmpnn_matched | T001-C006 | prodigy_dG_VH_record | -11.4 | kcal/mol | lower_better | platform Boltz2+Prodigy pair lane | full ECD 607 | historical-context (own run ID, half-chain dimer records) | ['run_001 metrics.csv'] |


</details>

<details>
<summary>Table 2: chat-observed table — 5 rows</summary>


Records: `run_006_antibmpnn_protenix_specialist_20261119`, `run_007_boltz2_readiness_specialist_20261120`.


[benchmark_comparison.csv](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_006_antibmpnn_protenix_specialist_20261119/artifacts/her2_results/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_value | published_units | new_run_value | new_run_units | comparison_scope | comparability_decision |
|---|---|---|---|---|---|---|
| interaction_score_REF15_final_best_diversity_run6 | -94.8663 | REU (Rosetta energy units) | not computed |  | whole-structure Rosetta REF15 vs no validated local scorer | non-comparable (different scoring protocol); qualitative control only |
| interaction_score_REF15_final_best_random_run4 | -92.6947 | REU | not computed |  | whole-structure Rosetta REF15 vs no validated local scorer | non-comparable (different scoring protocol); qualitative control only |
| interaction_score_REF15_initial_diversity_run6 | -49.6996 | REU | not computed |  | initial-state REF15 baseline | non-comparable (different scoring protocol); qualitative control only |
| interaction_score_REF15_initial_random_run4 | -48.9576 | REU | not computed |  | initial-state REF15 baseline | non-comparable (different scoring protocol); qualitative control only |
| interaction_score_pilot_prodigy_dg_reference | n/a (not a published endpoint) | kcal/mol | -20.2 | kcal/mol (Prodigy on no-MSA Protenix pose; FAILED positive control) | reference pose only; contacts domains I-III not domain IV | non-comparable and invalid (wrong-pose interface; positive control failed) |


</details>

<details>
<summary>Table 3: chat-observed table — 22 rows</summary>


Records: `run_008_igdesign_boltz2_specialist_20261123`.


[benchmark_comparison.csv](../../../../results/task_001_her2_trastuzumab_interaction_optimization/run_008_igdesign_boltz2_specialist_20261123/artifacts/run_001_antibmpnn_matched/benchmark_comparison.csv). Byte-identical copies are displayed once.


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
