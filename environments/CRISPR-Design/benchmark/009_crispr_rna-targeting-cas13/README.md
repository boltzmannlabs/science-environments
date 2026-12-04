# Task 009: crispr rna targeting cas13 — benchmark evidence

[Task definition](../../tasks/009_crispr_rna-targeting-cas13.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

The evaluations below support this task at the component level. They do not
establish full application or experimental validation. Shared evaluations reference
the same execution records and are not independent task replications.

Run history and cross-run comparison (Run-1 to Run-4): [below](#run-history-and-comparison).

| Evaluation | Definition and limitations | Completed report |
| --- | --- | --- |
| RFcombined published-method refit evaluation | [Evaluation definition](../009_crispr_rna-targeting-cas13/README.md#evaluation-007) | [Report](../../results/benchmarks/007_RFcombined/Run-4_2026-11-12/REPORT.md) |

## Evaluation 007

**RFcombined published-method refit evaluation**

### Evaluation definition

Completed1000native randomForest2000tree/mtry12fits using published2918row35feature matrix,sourceR3.5seed schedule,screen-balanced70/30splits and training-only scaling. All1000partitions/predictions independently verified.

Primary source(s): https://europepmc.org/articles/PMC7294996

### Scientific limits

Completed qualified published-method reimplementation,not exact replay of conflicting source variants:comparative code uses defaults/finalCVmtry10. Published precomputed features/globalfeatureselection inherited. Refit percentile spread is not independent-targetCI. GFPLOSO0.294688 limits transfer.

This benchmark evaluates a model endpoint, not a complete design application.

### Captured protocol and execution evidence

The following files are the original execution snapshots under `results/`; they
record inputs, splits, model identity or independent verification where available.

- [independent_verification.json](../../results/benchmarks/007_RFcombined/Run-4_2026-11-12/independent_verification.json)
- [protocol.json](../../results/benchmarks/007_RFcombined/Run-4_2026-11-12/protocol.json)

[Completed report](../../results/benchmarks/007_RFcombined/Run-4_2026-11-12/REPORT.md) · [Registry](../BENCHMARK_RUNS.md)

Original execution recipe: [inference.R](../../scripts/benchmarks/007_RFcombined/inference.R).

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
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/009_rna-targeting-cas13/Run-2_2026-11-12/README.md) | 2026-11-12 | 1,000 corrected refits executed after a first pilot was rejected (global scaling, arbitrary seed schedule). Leave-screen-out measured for four screens. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/009_rna-targeting-cas13/Run-3_2026-11-12/README.md) | 2026-11-12 | Refit distribution recomputed to full precision. No new refits. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | All 1,000 partitions and predictions independently verified (train/test disjoint). Carried forward from the native run, not re-fit. Entered the completed-only registry. | [RFcombined report](../../results/benchmarks/007_RFcombined/Run-4_2026-11-12/REPORT.md) |

### 1. Published reference

| Benchmark | Published value | Like-for-like? |
| --- | --- | --- |
| RFcombined median Spearman | ≈ 0.67 (Wessels et al. 2020, PMC7294996). The authors' own 1,000-row output table gives a median of 0.6691 with 2.5–97.5% percentiles 0.630–0.702 | Approximate: paper and code differ in parameters |

### 2. Results across runs

RFcombined over 1,000 screen-balanced 70/30 refits.

<!-- BEGIN run_comparison:cas13 -->
| Measure | Paper | Authors' output table | Run-2 | Run-3 | Run-4 | Δ Run-4 − Run-2 | Run-4 vs Run-3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Median Spearman over 1,000 refits | ≈ 0.67 (paper) | 0.6691 [0.6304, 0.7020] | 0.6673 | 0.6673 [0.6299, 0.7001] | 0.6673 [0.6299, 0.7001] | +0.0000 | identical |
| Same median, from the 1,000-row per-refit file | — | — | 0.6673 | — | 0.6673 | +0.0000 | identical |
| Per-refit file (1,000 rows) | — | author output table | recorded | — | recorded | — | byte-identical to Run-2 (SHA-256) |
<!-- END run_comparison:cas13 -->

Leave-one-screen-out transfer.

<!-- BEGIN run_comparison:cas13_loso -->
| Held-out screen | n | Run-2 Spearman | Run-4 Spearman | Agreement |
| --- | --- | --- | --- | --- |
| CD46 | 704 | 0.6186 | 0.6186 | identical |
| CD55 | 925 | 0.6332 | 0.6332 | identical |
| CD71 | 890 | 0.6232 | 0.6232 | identical |
| GFP | 399 | 0.2947 | 0.2947 | identical |
<!-- END run_comparison:cas13_loso -->

### 3. Reading

- **The first Run-2 pilot was rejected and excluded:** it used global instead of per-training-split scaling and an arbitrary seed schedule. Only the corrected refits are evidence.
- The corrected result, median ρ 0.6673 with a split/refit interval of 0.630–0.700, is consistent with the paper's ≈ 0.67 and falls inside the authors' output percentiles.
- **Run-4 adds verification, not a new number.** The per-refit file is byte-identical between Run-2 and Run-4, and recomputing all 1,000 replicates changed the median by less than 1e-15.
- Transfer is target-dependent: leave-screen-out Spearman is 0.62–0.63 for CD46, CD55 and CD71 but 0.29 for GFP.
- The interval describes split/refit variability, not uncertainty about a new target population. This is a qualified reimplementation (paper settings: 2,000 trees, mtry 12); the source code's comparative and cross-validation variants use different settings.
- **What is not validated:** TIGER, collateral cleavage, or whole-transcriptome specificity.
