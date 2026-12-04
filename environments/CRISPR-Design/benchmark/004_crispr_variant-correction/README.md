# Task 004: crispr variant correction — benchmark evidence

[Task definition](../../tasks/004_crispr_variant-correction.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

The evaluations below support this task at the component level. They do not
establish full application or experimental validation. Shared evaluations reference
the same execution records and are not independent task replications.

Run history and cross-run comparison (Run-1 to Run-4): [below](#run-history-and-comparison).

| Evaluation | Definition and limitations | Completed report |
| --- | --- | --- |
| BE-Hive BE4 any-edit efficiency | [Evaluation definition](../005_crispr_base-editing/README.md#evaluation-004) | [Report](../../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/REPORT.md) |
| PRIDICT2.0 published grouped OOF outcomes | [Evaluation definition](../006_crispr_prime-editing/README.md#evaluation-005) | [Report](../../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/REPORT.md) |
| DeepPrime base fixed test | [Evaluation definition](../006_crispr_prime-editing/README.md#evaluation-006) | [Report](../../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/REPORT.md) |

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
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/004_variant-correction/Run-2_2026-11-12/README.md) | 2026-11-12 | Three model components executed with fresh inference: BE-Hive BE4, PRIDICT2.0 and DeepPrime base. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/004_variant-correction/Run-3_2026-11-12/README.md) | 2026-11-12 | Metrics re-executed on retained predictions with cluster-aware intervals. No new inference. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | All three re-inferred natively and verified identical to Run-2. Entered the completed-only registry. | [BE-Hive report](../../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/REPORT.md) · [PRIDICT2 report](../../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/REPORT.md) · [DeepPrime report](../../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/REPORT.md) |

### 1. Published reference

| Benchmark | Published value | Like-for-like? |
| --- | --- | --- |
| PRIDICT2.0, Library-Diverse intended editing | ρ = 0.91 HEK293T (n = 22,619) and 0.81 K562 (n = 22,752), grouped five-fold cross-validation (Mathis et al., Nat Biotechnol 2024, PMC7617539, Fig. 1o–p) | Matched: same cohorts, same design |
| DeepPrime base, HEK293T/PE2 fixed test | No matched value recorded; the paper (Yu et al. 2023) is recorded as a breadth standard | None |
| BE-Hive BE4, external library | R ≈ 0.7 for efficiency on the paper's internal split (Arbab et al. 2020, PMC7384975) | No: different split and endpoint |

### 2. Results across runs

PRIDICT2.0, Spearman ρ [95% CI].

<!-- BEGIN run_comparison:pridict2 -->
| Cell line | Endpoint | n | Published | Run-2 | Run-3 | Run-4 | Δ Run-4 − published |
| --- | --- | --- | --- | --- | --- | --- | --- |
| HEK | averageedited | 22,619 | ρ = 0.91 | 0.9056 [0.9034, 0.9080] | 0.9056 [0.9027, 0.9082] | 0.9056 [0.9027, 0.9082] | -0.0044 |
| HEK | averageunintended | 22,619 | no matched value recorded | 0.3158 [0.3037, 0.3275] | 0.3158 [0.3023, 0.3292] | 0.3158 [0.3023, 0.3292] | — |
| HEK | averageunedited | 22,619 | no matched value recorded | 0.8886 [0.8858, 0.8913] | not reported | not reported | — |
| K562 | averageedited | 22,752 | ρ = 0.81 | 0.8081 [0.8035, 0.8130] | 0.8081 [0.8027, 0.8132] | 0.8081 [0.8027, 0.8132] | -0.0019 |
| K562 | averageunintended | 22,752 | no matched value recorded | 0.2741 [0.2619, 0.2871] | 0.2741 [0.2612, 0.2878] | 0.2741 [0.2612, 0.2878] | — |
| K562 | averageunedited | 22,752 | no matched value recorded | 0.7149 [0.7083, 0.7212] | not reported | not reported | — |
<!-- END run_comparison:pridict2 -->

DeepPrime base, Spearman ρ [95% CI].

<!-- BEGIN run_comparison:deepprime -->
| Cohort | n | Published | Run-2 (target-cluster CI) | Run-3 | Run-4 | Δ Run-4 − Run-2 | Run-4 vs Run-3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| HEK293T PE2 conventional scaffold fixed test | 28,883 | no matched value recorded | 0.8615 [0.8564, 0.8664] | 0.8615 [0.8568, 0.8661] | 0.8615 [0.8568, 0.8661] | +0.0000 | identical |
<!-- END run_comparison:deepprime -->

BE-Hive BE4, external-library transfer.

<!-- BEGIN run_comparison:behive -->
| Cohort | n | Published | Run-2 | Run-3 | Run-4 | Δ Run-4 − Run-2 | Run-4 vs Run-3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| HEK293T BE4 external disease library | 9,975 | R ≈ 0.7 on the paper's internal split (not like-for-like) | 0.1658 [0.1459, 0.1846] | 0.1658 [0.1461, 0.1855] | 0.1658 [0.1461, 0.1855] | +0.0000 | identical |
| same (Pearson r, Run-2) | 9,975 | — | 0.1764 [0.1563, 0.1964] | not reported | not reported | — | — |
<!-- END run_comparison:behive -->

### 3. Reading

- **All three components are stable across runs.** Run-4 equals Run-3 exactly, and its point estimates equal Run-2's; the columns differ only in how the interval was computed.
- PRIDICT2.0 reproduces its matched published reference to within rounding: 0.004 below the paper's 0.91 in HEK293T and 0.002 below 0.81 in K562.
- Unintended-edit prediction is much weaker (ρ 0.32 HEK293T, 0.27 K562) and is not a purity endpoint. Intended and unintended fractions stay in separate columns.
- BE-Hive BE4 transfers weakly to the external library (ρ 0.166). The paper's internal R ≈ 0.7 measures a different endpoint on its own split and is not a comparator.
- DeepPrime is evaluated on one matched condition only (HEK293T, PE2, conventional scaffold).
- **What this does not establish:** allele-specific repair of a pathogenic variant, HDR donor efficiency, or BE4max intended purity. These are the router's three model endpoints, not a correction benchmark.
