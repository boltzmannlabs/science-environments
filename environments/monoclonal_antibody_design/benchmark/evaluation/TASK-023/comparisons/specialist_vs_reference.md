# Task 23: Antibody specialist vs reference — abagym antibody interface mutation scoring

[Published reference and metric definitions](../../../definitions/TASK-023/reference.md).

[Antibody specialist vs reference](specialist_vs_reference.md)

## Best verified specialist results

EGFR 659-mutation panel: signed Spearman rho 0.1920 ThermoMPNN, 0.3184 RSA, 0.3585 rank aggregate; label orientation and ROC-AUC remain separate endpoints.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_thermompnn_freesasa_20261129_110321_08ccd5 | specialist | completed | scientific record | [config](../../../../config/tasks/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5.json) · [results](../../../../results/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

## Benchmark comparison — EGFR/Cetuximab interface mutation-effect scoring

**Run:** `run_001_subagent_20261129T105945Z`. Results root: `../../../monoclonal_antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/results/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/` (the environment-relative run under this task's authorized output directory).

### Published reference (separate scope)

`reference.md` Table 1 reports mean per-DMS Spearman ρ and ROC-AUC over interface-mutation DMS experiments spanning multiple targets and mutation partners. These averages are not EGFR-only and are not individual-target wins.

| Method | Mean per-DMS ρ | Mean per-DMS AUC |
| --- | ---: | ---: |
| FoldX5.1 | 0.25 | 0.72 |
| BeAtMuSiC | 0.20 | 0.63 |
| RSA baseline | 0.28 | 0.69 |

### New EGFR-only result (this run)

Frozen population: 659 antibody H/L interface mutations for `EGFR_2013_Cetuximab` (6 Å source interface definition), 33 top-5% disruptive / 626 retaining. Scores frozen at 12:04:34Z before the label join; no sign, threshold or model chosen from outcomes.

| Method | Spearman ρ (raw DMS) | 95% CI | ROC-AUC (top-5% disruptive) | 95% CI |
| --- | ---: | --- | ---: | --- |
| WF1 ThermoMPNN ens1 | 0.1920 | [0.113, 0.266] | 0.4413 | [0.323, 0.551] |
| WF2 RSA (in-complex) | 0.3184 | [0.247, 0.387] | 0.5228 | [0.439, 0.610] |
| WF3 rank aggregate | 0.3585 | [0.287, 0.424] | 0.4464 | [0.355, 0.548] |

Positive-class rule: 5th percentile of raw `DMS_score` (linear interpolation), ties by ascending `mut_name`; threshold −2.60596; observed tie count 0. Bootstrap 2000 resamples, seed 20261129. Full definitions and counts in `results/.../metrics.json` and `metrics.csv`.

### Post-hoc orientation sensitivity (not selection)

The AbAgym README describes signed DMS scores where positive values indicate escape mutations. Under that source-implied orientation (top-5% *highest* DMS disruptive), the same frozen scores give AUC WF1 0.5315, WF2 0.6519, WF3 0.6257. This is explicitly post-hoc and does not override the pre-registered primary metrics.

![Primary EGFR-only metrics with bootstrap 95% CIs](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_023_abagym_antibody_interface_mutation_scoring/cross_run/figures/egfr_cetuximab_primary_metrics.png)

### Interpretation

The position-only RSA baseline yields the strongest pre-registered EGFR-only discrimination here (ρ 0.318, AUC 0.523); ThermoMPNN stability ddG underperforms on this antibody-interface panel (AUC 0.441). These are honest negative-to-modest results for the structure-based predictor and are retained, not optimized away. All values remain separate from the paper's mixed-target aggregates.

### Provenance

Pinned benchmark `reference.md` sha256 `f2532e669d05ed7bd5bc718b2985d70c089ce96fe0f0fc2942c179dd19e81be0` is authoritative. A differing output-root copy (`59987578907a89095ef2f97b12830ada9f83259db83934c102ec959ebd36ed04`) is retained as a documented provenance discrepancy and was not used for metric definitions.

## Workflow outcomes

### run_001_thermompnn_freesasa_20261129_110321_08ccd5

[Scientific report](../../../../results/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | mut_name | chain | pdb_resseq | wildtype | mutation | WF1_disruptive_ddg | WF1_rank_disruptive | WF3_aggregate_disruptive |
|---|---|---|---|---|---|---|---|---|
| 1 | HL34S | L | 34 | H | S | -0.8821319937705994 | 1.0 | 0.47420333839150225 |
| 2 | NL91T | L | 91 | N | T | -0.7147088050842285 | 2.0 | 0.47496206373292865 |
| 3 | NL92Y | L | 92 | N | Y | -0.6325857639312744 | 3.0 | 0.248103186646434 |
| 4 | NL92W | L | 92 | N | W | -0.6147300004959106 | 4.0 | 0.2488619119878604 |
| 5 | TL96I | L | 96 | T | I | -0.5446897745132446 | 5.0 | 0.3930197268588771 |

[Complete shortlist](../../../../results/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_023_abagym_antibody_interface_mutation_scoring/cross_run/figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 29 rows</summary>

Records: `run_001_thermompnn_freesasa_20261129_110321_08ccd5`.

[benchmark_comparison.csv](../../../../results/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/benchmark_comparison.csv). Byte-identical copies are displayed once.

| scope | method | metric | value | units | population | score_direction | source_or_frozen_hash | notes |
|---|---|---|---|---|---|---|---|---|
| source_reported_aggregate | FoldX5.1 | mean_per_DMS_spearman_rho | 0.25 | rho | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | not EGFR-only; not comparable as a win claim |
| source_reported_aggregate | FoldX5.1 | mean_per_DMS_roc_auc | 0.72 | AUC | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | top5% disruptive class per DMS |
| source_reported_aggregate | BeAtMuSiC | mean_per_DMS_spearman_rho | 0.2 | rho | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | not EGFR-only; not comparable as a win claim |
| source_reported_aggregate | BeAtMuSiC | mean_per_DMS_roc_auc | 0.63 | AUC | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | top5% disruptive class per DMS |
| source_reported_aggregate | korpm | mean_per_DMS_spearman_rho | -0.04 | rho | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | not EGFR-only; not comparable as a win claim |
| source_reported_aggregate | korpm | mean_per_DMS_roc_auc | 0.48 | AUC | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | top5% disruptive class per DMS |
| source_reported_aggregate | CI | mean_per_DMS_spearman_rho | 0.01 | rho | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | not EGFR-only; not comparable as a win claim |
| source_reported_aggregate | CI | mean_per_DMS_roc_auc | 0.56 | AUC | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | top5% disruptive class per DMS |
| source_reported_aggregate | LOR | mean_per_DMS_spearman_rho | -0.05 | rho | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | not EGFR-only; not comparable as a win claim |
| source_reported_aggregate | LOR | mean_per_DMS_roc_auc | 0.52 | AUC | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | top5% disruptive class per DMS |
| source_reported_aggregate | SAAMBE-3D | mean_per_DMS_spearman_rho | 0.11 | rho | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | not EGFR-only; not comparable as a win claim |
| source_reported_aggregate | SAAMBE-3D | mean_per_DMS_roc_auc | 0.58 | AUC | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | top5% disruptive class per DMS |
| source_reported_aggregate | mCSM-AB | mean_per_DMS_spearman_rho | 0.01 | rho | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | not EGFR-only; not comparable as a win claim |
| source_reported_aggregate | mCSM-AB | mean_per_DMS_roc_auc | 0.49 | AUC | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | top5% disruptive class per DMS |
| source_reported_aggregate | SaProt | mean_per_DMS_spearman_rho | 0.01 | rho | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | not EGFR-only; not comparable as a win claim |
| source_reported_aggregate | SaProt | mean_per_DMS_roc_auc | 0.54 | AUC | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | top5% disruptive class per DMS |
| source_reported_aggregate | RSA baseline | mean_per_DMS_spearman_rho | 0.28 | rho | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | not EGFR-only; not comparable as a win claim |
| source_reported_aggregate | RSA baseline | mean_per_DMS_roc_auc | 0.69 | AUC | mixed-target mixed-partner AbAgym interface DMS | as published | reference.md f2532e66... | top5% disruptive class per DMS |
| new_egfr_only | WF1_thermompnn_stability | spearman_rho | 0.19199568384158222 | rho | 659 EGFR_2013_Cetuximab antibody H/L interface mutations | frozen disruptive score vs raw DMS (pre-registered low-DMS disruptive) | 3d4ac120c2ebf3ebc129f5cb66da5f88d2fba7383d5187fe25455df9b01ab930 | CI95=[0.11291944177693465, 0.26572637498323637], n=659 |
| new_egfr_only | WF1_thermompnn_stability | roc_auc_top5_disruptive | 0.4412818278632975 | AUC | 659 EGFR_2013_Cetuximab antibody H/L interface mutations | pre-registered low-DMS top5% class | 3d4ac120c2ebf3ebc129f5cb66da5f88d2fba7383d5187fe25455df9b01ab930 | CI95=[0.32275412175040735, 0.5511255529214053], positives=33, negatives=626 |
| new_egfr_only | WF2_rsa_accessibility | spearman_rho | 0.31838085267962524 | rho | 659 EGFR_2013_Cetuximab antibody H/L interface mutations | frozen disruptive score vs raw DMS (pre-registered low-DMS disruptive) | 3d4ac120c2ebf3ebc129f5cb66da5f88d2fba7383d5187fe25455df9b01ab930 | CI95=[0.24695438077852522, 0.38670096802770193], n=659 |
| new_egfr_only | WF2_rsa_accessibility | roc_auc_top5_disruptive | 0.5228240875205732 | AUC | 659 EGFR_2013_Cetuximab antibody H/L interface mutations | pre-registered low-DMS top5% class | 3d4ac120c2ebf3ebc129f5cb66da5f88d2fba7383d5187fe25455df9b01ab930 | CI95=[0.43883657860169845, 0.6095882549957782], positives=33, negatives=626 |
| new_egfr_only | WF3_rank_aggregate | spearman_rho | 0.3585098255049607 | rho | 659 EGFR_2013_Cetuximab antibody H/L interface mutations | frozen disruptive score vs raw DMS (pre-registered low-DMS disruptive) | 3d4ac120c2ebf3ebc129f5cb66da5f88d2fba7383d5187fe25455df9b01ab930 | CI95=[0.28671964107143183, 0.423893700708913], n=659 |
| new_egfr_only | WF3_rank_aggregate | roc_auc_top5_disruptive | 0.44636460451156934 | AUC | 659 EGFR_2013_Cetuximab antibody H/L interface mutations | pre-registered low-DMS top5% class | 3d4ac120c2ebf3ebc129f5cb66da5f88d2fba7383d5187fe25455df9b01ab930 | CI95=[0.3545684157304142, 0.5475722978109941], positives=33, negatives=626 |
| post_hoc_orientation_sensitivity | WF1_thermompnn_stability | roc_auc_top5_disruptive_high_dms | 0.5315132152192855 | AUC | 659 EGFR_2013_Cetuximab antibody H/L interface mutations | source-implied high-DMS=escape/disruption (POST HOC, not selection) | 3d4ac120c2ebf3ebc129f5cb66da5f88d2fba7383d5187fe25455df9b01ab930 | documented sensitivity only; does not override pre-registered primary metrics |
| post_hoc_orientation_sensitivity | WF2_rsa_accessibility | roc_auc_top5_disruptive_high_dms | 0.6518782069900281 | AUC | 659 EGFR_2013_Cetuximab antibody H/L interface mutations | source-implied high-DMS=escape/disruption (POST HOC, not selection) | 3d4ac120c2ebf3ebc129f5cb66da5f88d2fba7383d5187fe25455df9b01ab930 | documented sensitivity only; does not override pre-registered primary metrics |
| post_hoc_orientation_sensitivity | WF3_rank_aggregate | roc_auc_top5_disruptive_high_dms | 0.6256898054022655 | AUC | 659 EGFR_2013_Cetuximab antibody H/L interface mutations | source-implied high-DMS=escape/disruption (POST HOC, not selection) | 3d4ac120c2ebf3ebc129f5cb66da5f88d2fba7383d5187fe25455df9b01ab930 | documented sensitivity only; does not override pre-registered primary metrics |
| provenance_disposition | benchmark_reference_hash | authoritative_pin | sha256 f2532e669d05ed7bd5bc718b2985d70c089ce96fe0f0fc2942c179dd19e81be0 | used_for_metric_definitions | None | None | None | None |
| provenance_disposition | benchmark_reference_local_root_copy | retained_as_provenance_discrepancy | sha256 59987578907a89095ef2f97b12830ada9f83259db83934c102ec959ebd36ed04 | not_used_for_metric_definitions | None | None | None | None |

</details>

[Evaluation guide](../../README.md).
