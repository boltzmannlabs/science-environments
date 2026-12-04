# Task 003: crispr therapeutic in vivo — benchmark evidence

[Task definition](../../tasks/003_crispr_therapeutic-in-vivo.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

The evaluations below support this task at the component level. They do not
establish full application or experimental validation. Shared evaluations reference
the same execution records and are not independent task replications.

Run history and cross-run comparison (Run-1 to Run-4): [below](#run-history-and-comparison).

| Evaluation | Definition and limitations | Completed report |
| --- | --- | --- |
| CFD2016 experimentally assayed specificity | [Evaluation definition](../003_crispr_therapeutic-in-vivo/README.md#evaluation-003) | [Report](../../results/benchmarks/003_CFD2016/Run-4_2026-11-12/REPORT.md) |

## Evaluation 003

**CFD2016 experimentally assayed specificity**

### Evaluation definition

Native WTSpCas9 CFD2016 scores joined to1684explicitly assayed cellular sites:108positive,1576negative across9guides;correctedindel>=0.1%,3annotatedbulges excluded.

Primary source(s): Study PMID28459459; curated data https://ccsm.uth.edu/CRISPRoffT/

### Scientific limits

Negatives mean below the assay threshold in this condition, not universal noncleavage. Nominal0.1%AmpliSeq sensitivity, no individual-site read-depthLoD. Recall@500saturates due to panel exhaustion and is not genomewide recall. No variant/haplotype/SV evaluation.

This benchmark evaluates a model endpoint, not a complete design application.

### Captured protocol and execution evidence

The following files are the original execution snapshots under `results/`; they
record inputs, splits, model identity or independent verification where available.

- [metrics.json](../../results/benchmarks/003_CFD2016/Run-4_2026-11-12/metrics.json)
- [protocol.json](../../results/benchmarks/003_CFD2016/Run-4_2026-11-12/protocol.json)

[Completed report](../../results/benchmarks/003_CFD2016/Run-4_2026-11-12/REPORT.md) · [Registry](../BENCHMARK_RUNS.md)

Original execution recipe: [inference.R](../../scripts/benchmarks/003_CFD2016/inference.R).

## Run history and comparison

How this task's evidence evolved across the four benchmark campaigns. Each run states what
changed against the run before it, and a cell is comparable across runs only where the
cohort, endpoint and panel definition match. The full lineage, with the drawback found in
each run, is in the [run registry](../BENCHMARK_RUNS.md). Machine-readable links:
[run_registry.json](../run_registry.json). Every number below:
[run_comparison.csv](../run_comparison.csv).

| Run | Date | What changed for this task | Evidence |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | Not covered. | — |
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/003_therapeutic-in-vivo/Run-2_2026-11-12/README.md) | 2026-11-12 | CFD assayed-site panel executed. The first definition (V1) was replaced inside the run by the source-concordant V2. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/003_therapeutic-in-vivo/Run-3_2026-11-12/README.md) | 2026-11-12 | Cluster interval recomputed on the V2 panel. No new inference. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | CFD2016 scoring re-run natively and verified identical to Run-2. Entered the completed-only registry. | [CFD report](../../results/benchmarks/003_CFD2016/Run-4_2026-11-12/REPORT.md) |

### 1. Published reference

| Benchmark | Published value | Like-for-like? |
| --- | --- | --- |
| CFD2016 on assayed sites | No matched value. The nearest published anchor, Kaufmann et al. 2026 (≈ 77% recall at top-500 across 3,827 sites, 14 tools), uses a different site universe and ranking depth, so a direct comparison would be invalid | No |

### 2. Results across runs

Specificity: CFD2016 on the assayed-site panel, by definition version.

<!-- BEGIN run_comparison:specificity_versions -->
| Definition | Run | Positive definition | Sites | Average precision [95% CI] | PR-AUC (trapezoid) | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V1 | Run-2 | corrected indel > 0.1% | 1,687 (109 positive) | 0.1858 [0.0885, 0.3096] | 0.178893 | superseded inside Run-2 |
| V2 | Run-2 | ≥ 0.1%; 3 annotated bulges excluded | 1,684 (108 positive) | 0.1860 [0.0885, 0.3123] | 0.178991 | definition carried forward |
| V2 | Run-3 | same | 1,684 | 0.1860 [0.0874, 0.3083] | 0.178991 | metric re-execution; point estimate identical to Run-2 |
| V2 | Run-4 | same | 1,684 | 0.1860 [0.0874, 0.3083] | 0.178991 | fresh scoring verified; value and interval identical to Run-3 |
<!-- END run_comparison:specificity_versions -->

Recall at K on the same panel.

<!-- BEGIN run_comparison:specificity_recall -->
| Top K | Macro recall (Run-2, V2) | Macro precision (Run-2, V2) | Macro recall (Run-4 per-guide file) | Agreement |
| --- | --- | --- | --- | --- |
| 1 | 0.0215 | 0.3333 | 0.0215 | identical |
| 5 | 0.0837 | 0.2889 | 0.0837 | identical |
| 10 | 0.1418 | 0.2111 | 0.1418 | identical |
| 20 | 0.2467 | 0.1667 | 0.2467 | identical |
| 50 | 0.3813 | 0.1156 | 0.3813 | identical |
| 100 | 0.6569 | 0.0973 | 0.6569 | identical |
| 500 | 1.0000 | 0.0837 | 1.0000 | identical |
<!-- END run_comparison:specificity_recall -->

### 3. Reading

- Average precision is 0.1860 with a wide guide-cluster interval (0.087–0.308): nine guides and 108 positives among 1,684 assayed sites carry the estimate. Positive prevalence is 6.4%.
- **The run-to-run differences here are definition and interval changes, not score changes.** V1 to V2 moved the point estimate by about 0.0002; Run-3 and Run-4 give the same value and interval.
- Run-4's per-guide recall file reproduces Run-2's macro recall wherever the metric is defined.
- Only 23 of the 108 positive sites (21%) are eligible under a necessary NGG, ≤ 3-mismatch search. The panel therefore ranks sites that were nominated and assayed; it does not estimate genome-wide nomination recall.
- **What this does not establish:** delivery, in-vivo efficacy, patient haplotypes, therapeutic safety or any clinical detection limit. Computational output nominates candidates for experimental off-target assessment and never clears them. The variant-aware layer (E3c) is required for this profile and is not installed.
