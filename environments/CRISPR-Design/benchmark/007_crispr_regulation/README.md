# Task 007: crispr regulation — benchmark evidence

[Task definition](../../tasks/007_crispr_regulation.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

This task has **no completed evaluation in the active registry**. Its only executed evidence
is a geometric test of the CRISPRi TSS-window rule (Run-2). That test is not the learned
CRISPRi activity model, covers neither chromatin features nor CRISPRa, and establishes no
full application or experimental validation.

| Evaluation | Status | Latest run | Evidence |
| --- | --- | --- | --- |
| CRISPRi fixed TSS-window component test | component only; not in the completed-only registry | Run-2_2026-11-12 | [Run-2 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/007_regulation/Run-2_2026-11-12/README.md) · [Run-3 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/007_regulation/Run-3_2026-11-12/README.md) · [Run history](#run-history-and-comparison) |

## Evaluation 007-window

**CRISPRi fixed TSS-window component test** — numbered by task; this is not an entry in
the completed-only registry.

### Evaluation definition

Test of one design rule on held-out CRISPRi guides: a guide counts as "in window" when its
source-coordinate distance to the annotated transcription start site lies in [−75, +200] bp.
Positive phenotype: source normalized guide activity ≥ 0.75 — this is a normalized activity
threshold, not 75% knockdown. 3,607 held-out guides across 307 genes; train and test gene
sets disjoint; source hg19/FANTOM/Ensembl-fallback TSS coordinates retained without assembly
conversion. The full Horlbeck 808-feature model, chromatin transformation and learned weights
are not reproduced, and no nuclease activity score is used as a surrogate.

Primary source(s): https://europepmc.org/articles/PMC5094855

### Scientific limits

A fixed window gate is neither the learned CRISPRi activity model nor an essential-gene
screen. Source-coordinate distances are retained, so the modern GENCODE 49 adapter is not
validated on these hg19 annotations. CRISPRa prediction was not run.

This benchmark evaluates a single rule, not a complete design application.

### Captured protocol and execution evidence

The following files are the original execution snapshots retained in the historical
archive; they record inputs, splits and the resulting metrics.

- [CRISPRi_window_component.json](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/CRISPRi_window_component.json)
- [CRISPRi_recovered_split_schema.json](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/CRISPRi_recovered_split_schema.json)
- [CRISPRi_component_phenotype_metrics.json](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/CRISPRi_component_phenotype_metrics.json)

Original execution scripts:
[evaluate_CRISPRi_window_component.py](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/evaluate_CRISPRi_window_component.py)
and [recover_crispria_original_splits.py](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/recover_crispria_original_splits.py).

## Run history and comparison

| Run | Date | What changed for this task | Evidence |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | Not covered. | — |
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/007_regulation/Run-2_2026-11-12/README.md) | 2026-11-12 | Window component test executed on 3,607 held-out guides / 307 genes. The learned model and CRISPRa were not run. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/007_regulation/Run-3_2026-11-12/README.md) | 2026-11-12 | No new value: the Run-2 result was retained in the measured-label audit. Status unchanged. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | The original CRISPRi/a Python 2.7 environment was created and its imports succeeded, but the benchmark was **not admitted**: the full protocol needs the hg19 genome and exact K562 DNase/FAIRE/MNase tracks, which were not available. No TSS-rule surrogate was accepted into the registry. | [Attempt record](../BENCHMARK_RUNS.md#run-4-completed-only-publication-with-fresh-native-inference-retries) |

### 1. Published reference

Horlbeck et al. 2016 (*eLife* 5:e19760; PMC5094855) report that compact 5-guide libraries
detect over 90% of essential genes — a library-level phenotypic result. It is not a per-guide
activity benchmark and is not a like-for-like comparator for the window test; no difference
is computed against it. No dedicated CRISPRi/a deep-learning model from 2024–26 was found
during curation.

### 2. Results across runs

<!-- BEGIN run_comparison:crispri_window -->
| Metric | Run-2 (component test) | Run-3 | Run-4 | Published |
| --- | --- | --- | --- | --- |
| Precision | 0.2546 [0.2396, 0.2717] | retained; no new value | not in the completed registry | > 90% essential-gene detection with 5-guide libraries (not like-for-like) |
| Recall | 0.7642 [0.7319, 0.7947] | retained; no new value | not in the completed registry | — |
| AUROC (binary window) | 0.5201 | retained; no new value | not in the completed registry | — |
<!-- END run_comparison:crispri_window -->

### 3. Reading

- The window rule recovers 76.4% of high-activity guides at 25.5% precision; the binary
  window AUROC of 0.52 is close to chance, so on its own "inside the window" separates
  active from inactive guides only weakly. The rule is a placement filter, not an activity
  estimate.
- Nothing changed between Run-2 and Run-4: there is one measurement, retained. A later run
  has not improved on it, and the attempt to do so in Run-4 failed on missing inputs.
- mRNA knockdown and protein outcomes are experimental endpoints and distinct from each
  other and from activity scores; partial knockdown is not knockout.
- Remaining scope: the full 808-feature CRISPRi model, CRISPRa scoring, and any screen-level
  essentiality validation. Essentiality-screen use inherits the confound flags of
  [task 011](../011_crispr_library-screen-design/README.md).

No experimental validation; `best_design=null`. Task result record:
[Run-2_2026-11-12](../../results/007_crispr_regulation/Run-2_2026-11-12/REPORT.md).
