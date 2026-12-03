# Task 22: Antibody specialist vs reference — abbind antibody binding ddg prediction

[Published reference and metric definitions](../../../definitions/TASK-022/reference.md).

[Antibody specialist vs reference](specialist_vs_reference.md)

## Best verified specialist results

HER2 archived-score assessment: Pearson r 0.37876 FoldX, −0.03039 STATIUM, −0.00724 Rosetta, 0.50919 Discovery Studio; method cohorts differ (38/38/32/32).

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_foldx_discovery_studio_20261129_110313_ec9fc3 | specialist | completed | scientific record | [config](../../../../config/tasks/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3.json) · [results](../../../../results/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

## Comparison — Task 022 HER2/Trastuzumab binding ΔΔG (run_001_subagent_20261129T105945Z)

Run: `run_001_subagent_20261129T105945Z`. Full report: results (original locator unavailable in this checkout: `../../../../monoclonal_antibody_design/task_022_abbind_antibody_binding_ddg_prediction/run_001_subagent_20261129T105945Z/results/task_022_abbind_antibody_binding_ddg_prediction/run_001_subagent_20261129T105945Z/report.md`). Source panel: 38 exact 1N8Z AB-Bind records.

### Newly calculated 1N8Z values (archived prediction scores, frozen protocol)

| Method | n matched | Pearson r | Spearman ρ | ROC-AUC (all nonzero) | Strict |ΔΔG|>1 AUC |
| --- | ---: | ---: | ---: | ---: | --- |
| foldx | 38 | 0.379 | 0.375 | 0.687 | UNDEFINED (0 improved, 12 weakened) |
| statium | 38 | -0.030 | -0.017 | 0.500 | UNDEFINED (0 improved, 12 weakened) |
| rosetta | 32 | -0.007 | 0.258 | 0.575 | UNDEFINED (0 improved, 9 weakened) |
| discoverystudio | 32 | 0.509 | 0.486 | 0.680 | UNDEFINED (0 improved, 9 weakened) |

FoldX and STATIUM cover the full 38-row panel; Rosetta and Discovery Studio cover 32 rows each with no imputation. Dedup sensitivity is in `metrics.csv` (secondary, not primary).

### Paper-reported context (separate scope, NOT 1N8Z baselines)

| Method | Metric | Paper value | Scope |
| --- | --- | --- | --- |
| FoldX | Pearson r | 0.34 | whole AB-Bind dataset |
| STATIUM | ROC-AUC | 0.81 | 527 mutants |ΔΔG|>1, whole dataset |
| FoldX | ROC-AUC | 0.87 | same whole-dataset subset |
| Discovery Studio | ROC-AUC | 0.88 | same whole-dataset subset |

These are dataset-level aggregates, not thresholds or individual-target baselines; a 1N8Z-only number cannot be claimed as a win over them.

### Figures

![Newly calculated correlations](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_022_abbind_antibody_binding_ddg_prediction/cross_run/figures/results_comparison.png)
Figure 1. Pearson r from the frozen evaluation on matched 1N8Z source rows; counts are real matched rows, not metric values.

![FoldX predicted vs observed](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_022_abbind_antibody_binding_ddg_prediction/cross_run/figures/workflow_results.png)
Figure 2. FoldX archived ΔΔG predictions against evaluator-held experimental ΔΔG on all 38 1N8Z source rows (with fitted line); this is a descriptive evaluator figure, not a recalibration.

EP04 (strict |ΔΔG|>1 kcal/mol) is undefined for every method: the 1N8Z high-effect subset contains no improved-binding examples. Evidence and limitations, including a disclosed pre-freeze label exposure, are documented in the run report.

## Workflow outcomes

### run_001_foldx_discovery_studio_20261129_110313_ec9fc3

[Scientific report](../../../../results/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | source_row_id | mutation_string | method | predicted_ddg_kcal_per_mol | scoring_status |
|---|---|---|---|---|---|
| 1 | AB1N8Z_0328 | H:D98W | FoldX (archived) | -0.916 | scored |
| 2 | AB1N8Z_0351 | L:S50A | FoldX (archived) | -0.511 | scored |
| 3 | AB1N8Z_0337 | H:Y100aF | FoldX (archived) | -0.338 | scored |
| 4 | AB1N8Z_0338 | H:Y100aF | FoldX (archived) | -0.338 | scored |
| 5 | AB1N8Z_0343 | L:D28N | FoldX (archived) | -0.191 | scored |

[Complete shortlist](../../../../results/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_022_abbind_antibody_binding_ddg_prediction/cross_run/figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 12 rows</summary>

Records: `run_001_foldx_discovery_studio_20261129_110313_ec9fc3`.

[benchmark_comparison.csv](../../../../results/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/benchmark_comparison.csv). Byte-identical copies are displayed once.

| scope | record_id | source_id | metric_id | method | metric | value | unit | evaluated_population | n | value_kind | provenance | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| paper_reported | P1 | Sirin2016_AB-Bind | EP01 | FoldX | Pearson r | 0.34 | dimensionless | whole AB-Bind dataset (dataset-level aggregate) | not 1N8Z | source_reported | benchmark reference.md; PMC4815335 | NOT a 1N8Z baseline or threshold |
| paper_reported | P2 | Sirin2016_AB-Bind | EP03 | STATIUM | ROC-AUC | 0.81 | dimensionless | 527 mutants &#124;ddG&#124;&gt;1.0 kcal/mol whole AB-Bind dataset | 527 | source_reported | benchmark reference.md; PMC4815335 | Whole-dataset; inapplicable to 1N8Z-only strict subset |
| paper_reported | P3 | Sirin2016_AB-Bind | EP03 | FoldX | ROC-AUC | 0.87 | dimensionless | 527 mutants &#124;ddG&#124;&gt;1.0 kcal/mol whole AB-Bind dataset | 527 | source_reported | benchmark reference.md; PMC4815335 | Whole-dataset; inapplicable to 1N8Z-only strict subset |
| paper_reported | P4 | Sirin2016_AB-Bind | EP03 | Discovery Studio | ROC-AUC | 0.88 | dimensionless | 527 mutants &#124;ddG&#124;&gt;1.0 kcal/mol whole AB-Bind dataset | 527 | source_reported | benchmark reference.md; PMC4815335 | Whole-dataset; inapplicable to 1N8Z-only strict subset |
| newly_calculated | N-foldx-EP01 | AB-Bind_f5af13df_archive | EP01 | foldx | Pearson r | 0.378757 | dimensionless | matched 1N8Z source rows | 38 | computed_from_archived_predictions_vs_evaluator_labels | ABbind_compt_data.zip; frozen 2026-11-29 | archived scores, not fresh inference |
| newly_calculated | N-foldx-EP04 | AB-Bind_f5af13df_archive | EP04 | foldx | ROC-AUC strict &#124;ddG&#124;&gt;1 |  | not applicable | strict &#124;ddG&#124;&gt;1 1N8Z subset | 0 improved / 12 weakened | unavailable | evaluator-held labels joined once | UNDEFINED: UNDEFINED: empty improved-binding class (n_positive=0) |
| newly_calculated | N-statium-EP01 | AB-Bind_f5af13df_archive | EP01 | statium | Pearson r | -0.030392 | dimensionless | matched 1N8Z source rows | 38 | computed_from_archived_predictions_vs_evaluator_labels | ABbind_compt_data.zip; frozen 2026-11-29 | archived scores, not fresh inference |
| newly_calculated | N-statium-EP04 | AB-Bind_f5af13df_archive | EP04 | statium | ROC-AUC strict &#124;ddG&#124;&gt;1 |  | not applicable | strict &#124;ddG&#124;&gt;1 1N8Z subset | 0 improved / 12 weakened | unavailable | evaluator-held labels joined once | UNDEFINED: UNDEFINED: empty improved-binding class (n_positive=0) |
| newly_calculated | N-rosetta-EP01 | AB-Bind_f5af13df_archive | EP01 | rosetta | Pearson r | -0.007243 | dimensionless | matched 1N8Z source rows | 32 | computed_from_archived_predictions_vs_evaluator_labels | ABbind_compt_data.zip; frozen 2026-11-29 | archived scores, not fresh inference |
| newly_calculated | N-rosetta-EP04 | AB-Bind_f5af13df_archive | EP04 | rosetta | ROC-AUC strict &#124;ddG&#124;&gt;1 |  | not applicable | strict &#124;ddG&#124;&gt;1 1N8Z subset | 0 improved / 9 weakened | unavailable | evaluator-held labels joined once | UNDEFINED: UNDEFINED: empty improved-binding class (n_positive=0) |
| newly_calculated | N-discoverystudio-EP01 | AB-Bind_f5af13df_archive | EP01 | discoverystudio | Pearson r | 0.509189 | dimensionless | matched 1N8Z source rows | 32 | computed_from_archived_predictions_vs_evaluator_labels | ABbind_compt_data.zip; frozen 2026-11-29 | archived scores, not fresh inference |
| newly_calculated | N-discoverystudio-EP04 | AB-Bind_f5af13df_archive | EP04 | discoverystudio | ROC-AUC strict &#124;ddG&#124;&gt;1 |  | not applicable | strict &#124;ddG&#124;&gt;1 1N8Z subset | 0 improved / 9 weakened | unavailable | evaluator-held labels joined once | UNDEFINED: UNDEFINED: empty improved-binding class (n_positive=0) |

</details>

[Evaluation guide](../../README.md).
