# Task 013: crispr microbial — benchmark evidence

[Task definition](../../tasks/013_crispr_microbial.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

This task has **no completed evaluation in the active registry**. Its only benchmark
evidence is a replay of the published MERF bacterial CRISPRi predictions (Run-2) against
gene-held-out measurements. It is not fresh bacterial inference, and bacterial CRISPRi
depletion does not validate nuclease knockout.

| Evaluation | Status | Latest run | Evidence |
| --- | --- | --- | --- |
| MERF bacterial CRISPRi author-score replay | author-score replay; not in the completed-only registry | Run-2_2026-11-12 | [Run-2 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/013_microbial/Run-2_2026-11-12/README.md) · [Run-3 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/013_microbial/Run-3_2026-11-12/README.md) · [Run history](#run-history-and-comparison) |

## Evaluation 013

**MERF bacterial CRISPRi author-score replay** — numbered by task; this is not an entry in
the completed-only registry.

### Evaluation definition

Replay of the source paper's published metric on its public gene-held-out prediction file:
within each held-out fold, Spearman correlation per gene, aggregated the way the source
aggregates it — per gene **per source dataset**, then the median over valid gene-by-dataset
values. 642 comparisons. The earlier pooled-gene aggregation is kept only as a sensitivity
record, because it is not the published endpoint. 1,000 gene-cluster bootstraps.

Primary source(s): https://europepmc.org/articles/PMC10782694

### Scientific limits

A metric replay on public prediction files. Bacterial features and models were not
re-executed, sequence identities and training memberships cannot be fully audited from the
serialized predictions, and this is not the independent nine-gene purine validation screen.
No human-trained score is used under any weighting.

### Captured protocol and execution evidence

The following files are the original execution snapshots retained in the historical
archive.

- [bacterial_source_faithful_replay.json](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_source_faithful_replay.json)
- [bacterial_source_faithful_gene_dataset_metrics.csv](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_source_faithful_gene_dataset_metrics.csv)
- [bacterial_metric_replay.json](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_metric_replay.json) — the superseded first pass

Original execution scripts:
[replay_bacterial_source_aggregation.py](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/replay_bacterial_source_aggregation.py)
and [replay_bacterial_gene_CV_metrics.py](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/replay_bacterial_gene_CV_metrics.py).

## Run history and comparison

| Run | Date | What changed for this task | Evidence |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | Not covered. | — |
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/013_microbial/Run-2_2026-11-12/README.md) | 2026-11-12 | Two aggregations were executed. The **first pass pooled genes** and gave a median of 0.3357, well below the paper's 0.396. Recovering the source aggregation (per gene, per dataset) raised the median to 0.3814. The source-faithful figure is the current endpoint; the first pass is retained as a sensitivity record. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/013_microbial/Run-3_2026-11-12/README.md) | 2026-11-12 | No new value: the source-faithful replay was retained. The gap to the paper's rounded headline remains unresolved. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | Not admitted to the completed-only registry: an author-score replay is not a native model evaluation. | [Registry](../BENCHMARK_RUNS.md) |

### 1. Published reference

Yu et al. 2024 (*Genome Biol*; PMC10782694): gene-cross-validation median Spearman of 0.396
(rounded), as recorded with the replay. This is a matched comparator — same prediction
artifact, same aggregation — and the difference of about 0.015 is retained as an unresolved
discrepancy rather than explained away.

### 2. Results across runs

<!-- BEGIN run_comparison:microbial -->
| Aggregation | n | Median Spearman [95% CI] | Published | Δ vs published | Status |
| --- | --- | --- | --- | --- | --- |
| pooled-gene (first pass) | 7,400 observations | 0.3357 [0.3026, 0.3691] | 0.396 (rounded) | -0.0603 | retained as sensitivity only |
| gene x dataset (source-faithful) | 642 comparisons | 0.3814 [0.3378, 0.4250] | 0.396 (rounded) | -0.0146 | current endpoint; difference unresolved |
<!-- END run_comparison:microbial -->

### 3. Reading

- The run-to-run difference here is a correction inside Run-2, not a new measurement: the
  same published predictions score 0.3357 under a pooled-gene aggregation and 0.3814 under
  the source's gene-by-dataset aggregation. Only the second is comparable with the paper.
- The three source datasets are uneven: medians 0.418, 0.400 and 0.358 on 171, 171 and 300
  comparisons.
- What this does not show: that a bacterial model was run here, or that nuclease knockout
  (for example lacZ disruption) is validated. Essentiality, growth and competitive fitness
  remain experimental endpoints.
- Remaining scope: fresh bacterial inference (Guo-2018 knockout predictor; Yu-2024 CRISPRi
  model), and the independent validation screen.

No experimental validation; `best_design=null`. Task result record:
[Run-2_2026-11-12](../../results/013_microbial_crispr_design/Run-2_2026-11-12/REPORT.md).
