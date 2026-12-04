# Task 010: crispr diagnostics — benchmark evidence

[Task definition](../../tasks/010_crispr_diagnostics.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

This task has **no completed evaluation in the active registry**. Its latest evidence is a
numeric replay of the EasyDesign authors' published scores (Run-3), which is not model
inference. Pathogen-targeting sequence design stays review-only: the replay loaded numeric
score and fluorescence columns only — no target or guide sequences, no inference and no
design.

| Evaluation | Status | Latest run | Evidence |
| --- | --- | --- | --- |
| EasyDesign numeric author-score replay | author-score replay; not in the completed-only registry | Run-3_2026-11-12 | [Run-2 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/010_diagnostics/Run-2_2026-11-12/README.md) · [Run-3 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/010_diagnostics/Run-3_2026-11-12/README.md) · [Run history](#run-history-and-comparison) |

## Evaluation 010

**EasyDesign numeric author-score replay** — numbered by task; this is not an entry in the
completed-only registry.

### Evaluation definition

Spearman correlation between each of six EasyDesign model scores published by the authors
(CNN12ae, CNN12a, CNND, Transformer12ae, Transformer12a, TransformerD) and the measured
fluorescence activity, on the numeric table supplied with the paper. Two cohorts are
reported: each model's available rows, and the 859 rows for which all six models and the
measured value are numeric. Dash placeholders are treated as missing predictions, never as
zeros. 1,000 percentile resamples over rows; shared-target dependence is not modelled.

Primary source(s): https://europepmc.org/articles/PMC11316927

### Scientific limits

Numeric author scores only: this does not independently verify model inference or the
original train/test partition. No clinical sensitivity, specificity or limit of detection
follows, and no pathogen design or scoring was performed.

### Captured protocol and execution evidence

The following files are the original execution snapshots retained in the historical
archive.

- [diagnostic_review_limits.json](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/protocols/diagnostic_review_limits.json)
- [diagnostic_numeric_inputs_only.csv](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/data/diagnostic_numeric_inputs_only.csv)
- [diagnostic_missingness.csv](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/diagnostic_missingness.csv)

Original execution script:
[publication_label_benchmark.py](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/scripts/publication_label_benchmark.py).

## Run history and comparison

| Run | Date | What changed for this task | Evidence |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | Not covered. | — |
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/010_diagnostics/Run-2_2026-11-12/README.md) | 2026-11-12 | **Incomplete.** The replay script met nonnumeric dash tokens; the edited script was not rerun. No diagnostic accuracy accepted. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/010_diagnostics/Run-3_2026-11-12/README.md) | 2026-11-12 | **Completed as a numeric-only replay.** Dashes handled as missing; per-model availability reported; paired comparison restricted to the 859 common rows. Status changed to `COMPLETED_NUMERIC_AUTHOR_SCORE_REPLAY` — the only per-task status that changed between Run-2 and Run-3. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | Not admitted to the completed-only registry: an author-score replay is not a native model evaluation. The Run-3 numbers remain the latest evidence. | [Registry](../BENCHMARK_RUNS.md) |

### 1. Published reference

Huang et al. 2024 (*iMeta*; PMC11316927): Spearman ρ 0.812 on 11,496 validated Cas12a
detection cases. The replay works on the paper's numeric table (1,358 measured rows for the
lead model), not on the full 11,496-case set, so agreement is approximate rather than a
matched reproduction.

### 2. Results across runs

<!-- BEGIN run_comparison:diagnostics -->
| EasyDesign model (author scores) | Available rows | ρ, available-case [95% CI] | Common rows | ρ, 859 common rows [95% CI] | Published |
| --- | --- | --- | --- | --- | --- |
| CNN12ae | 1,358 | 0.8124 [0.7932, 0.8289] | 859 | 0.6724 [0.6243, 0.7129] | ρ = 0.812 on 11,496 cases |
| CNN12a | 862 | 0.6569 [0.6142, 0.6965] | 859 | 0.6573 [0.6103, 0.6985] | — |
| CNND | 859 | 0.6206 [0.5704, 0.6616] | 859 | 0.6206 [0.5704, 0.6616] | — |
| Transformer12ae | 862 | 0.4675 [0.4114, 0.5224] | 859 | 0.4676 [0.4087, 0.5224] | — |
| Transformer12a | 862 | 0.5417 [0.4938, 0.5878] | 859 | 0.5430 [0.4894, 0.5896] | — |
| TransformerD | 862 | 0.5325 [0.4799, 0.5828] | 859 | 0.5337 [0.4784, 0.5834] | — |
<!-- END run_comparison:diagnostics -->

### 3. Reading

- This is the one task whose evidence status changed between runs: incomplete in Run-2,
  completed as a replay in Run-3.
- The headline depends on the denominator. The lead model's available-case ρ (0.8124, n =
  1,358) reproduces the paper's rounded 0.812, but on the 859 rows shared by all six models
  it falls to 0.6724. Only the common-row subset supports a paired comparison between
  models; the available-case columns have unequal denominators.
- Coverage is unequal: five of the six score columns are numeric for 859–862 of 1,358 rows.
- What this does not show: that any model was run, that the original split is independent,
  or anything about assay sensitivity or detection limits.
- Remaining scope: native EasyDesign inference on non-pathogen or synthetic targets, and a
  target-independent split.

No experimental validation; `best_design=null`. Task result record:
[Run-2_2026-11-12](../../results/010_diagnostics_pathogen/Run-2_2026-11-12/REPORT.md).
