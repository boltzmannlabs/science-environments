# Task 011: crispr library screen design — benchmark evidence

[Task definition](../../tasks/011_crispr_library-screen-design.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

The evaluations below support this task at the component level. They do not
establish full application or experimental validation. Shared evaluations reference
the same execution records and are not independent task replications.

Run history and cross-run comparison (Run-1 to Run-4): [below](#run-history-and-comparison).

| Evaluation | Definition and limitations | Completed report |
| --- | --- | --- |
| RS3 Sequence held-out activity | [Evaluation definition](../002_crispr_knockout/README.md#evaluation-001) | [Report](../../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/REPORT.md) |
| CRISPRon v1 external activity | [Evaluation definition](../002_crispr_knockout/README.md#evaluation-002) | [Report](../../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/REPORT.md) |

## Run history and comparison

How this task's evidence evolved across the four benchmark campaigns. Each run states what
changed against the run before it, and a cell is comparable across runs only where the
cohort, endpoint and panel definition match. The full lineage, with the drawback found in
each run, is in the [run registry](../BENCHMARK_RUNS.md). Machine-readable links:
[run_registry.json](../run_registry.json). Every number below:
[run_comparison.csv](../run_comparison.csv).

| Run | Date | What changed for this task | Evidence |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | Not covered. The one cohort that was run (n ≈ 11,500) made nDCG@20 degenerate. | [First-runs report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/REPORT_2026-11-10_first-runs.md) |
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/011_library-screen-design/Run-2_2026-11-12/README.md) | 2026-11-12 | Shared Cas9 guide-level evaluation executed; within-gene rank loss and an explicitly defined nDCG@20 added. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/011_library-screen-design/Run-3_2026-11-12/README.md) | 2026-11-12 | Metrics re-executed on retained predictions: deduplicated panel, cluster intervals, paired differences. No new inference. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | RS3 Sequence re-inferred and verified identical to Run-2; CRISPRon v1 carried forward. Both entered the completed-only registry. | [RS3 report](../../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/REPORT.md) · [CRISPRon report](../../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/REPORT.md) |

### 1. Published reference

| Benchmark | Published value | Like-for-like? |
| --- | --- | --- |
| RS3 Sequence, six held-out cohorts | No per-cohort value is recorded in this repository. DeWeirdt et al. 2022 (PMC9448816) define the cohorts; the run reproduces their protocol (23,629 unique held-out contexts match the source) | Protocol-level only |
| CRISPRon v1, same cohorts | Internal ρ 0.80 on its own held-out split; external sets 0.46–0.68 (Xiang et al. 2021, PMC8163799) | No: different split and training-exclusion protocol |
| Cross-tool context | Non-training ρ 0.341–0.436 (Haeussler et al. 2016); independent-data ceiling ≈ 0.7 (Konstantakos et al. 2022) | Context only |
| Library-level utility | Score-based 3-guide libraries match larger unscored libraries (Lukasiak et al. 2024); RS3 tiling library of 84,609 sgRNAs (DeWeirdt et al. 2022) | Not like-for-like: screen-level results |

### 2. Results across runs

Cas9 activity, Spearman ρ [95% CI].

<!-- BEGIN run_comparison:cas9_cohorts -->
| Cohort | n | Model | Published | Run-2 source-weighted | Run-2 deduplicated | Run-3 (retained predictions) | Run-4 (fresh, verified) | Δ Run-4 − Run-2 (dedup.) | Run-4 vs Run-3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Aguirre2016 | 7,716 | RS3 Sequence | no per-cohort value recorded | 0.5505 [0.5330, 0.5662] | 0.5510 [0.5350, 0.5673] | 0.5510 [0.5358, 0.5665] | 0.5510 [0.5358, 0.5665] | +0.0000 | identical |
| Aguirre2016 | 7,716 | CRISPRon v1 | no per-cohort value recorded | 0.5391 [0.5234, 0.5548] | 0.5390 [0.5227, 0.5558] | 0.5390 [0.5225, 0.5537] | 0.5390 [0.5225, 0.5537] | +0.0000 | identical |
| Behan2019 | 6,974 | RS3 Sequence | no per-cohort value recorded | 0.2658 [0.2437, 0.2891] | 0.2659 [0.2428, 0.2890] | 0.2659 [0.2419, 0.2872] | 0.2659 [0.2419, 0.2872] | +0.0000 | identical |
| Behan2019 | 6,974 | CRISPRon v1 | no per-cohort value recorded | 0.2237 [0.2025, 0.2475] | 0.2228 [0.1984, 0.2456] | 0.2228 [0.2002, 0.2466] | 0.2228 [0.2002, 0.2466] | +0.0000 | identical |
| Chari2015 | 1,129 | RS3 Sequence | no per-cohort value recorded | 0.4356 [0.3872, 0.4856] | 0.4362 [0.3883, 0.4785] | 0.4362 [0.3861, 0.4817] | 0.4362 [0.3861, 0.4817] | +0.0000 | identical |
| Chari2015 | 1,129 | CRISPRon v1 | no per-cohort value recorded | 0.4747 [0.4266, 0.5179] | 0.4754 [0.4280, 0.5180] | 0.4754 [0.4255, 0.5219] | 0.4754 [0.4255, 0.5219] | +0.0000 | identical |
| Kim2019_test | 518 | RS3 Sequence | no per-cohort value recorded | 0.7890 [0.7508, 0.8234] | 0.7890 [0.7480, 0.8240] | 0.7890 [0.7506, 0.8241] | 0.7890 [0.7506, 0.8241] | +0.0000 | identical |
| Kim2019_test | 518 | CRISPRon v1 | no per-cohort value recorded | 0.8970 [0.8766, 0.9139] | 0.8970 [0.8761, 0.9143] | 0.8970 [0.8774, 0.9132] | 0.8970 [0.8774, 0.9132] | +0.0000 | identical |
| Koike-Yusa2014 | 6,666 | RS3 Sequence | no per-cohort value recorded | 0.4141 [0.3949, 0.4350] | 0.4160 [0.3954, 0.4361] | 0.4160 [0.3956, 0.4367] | 0.4160 [0.3956, 0.4367] | +0.0000 | identical |
| Koike-Yusa2014 | 6,666 | CRISPRon v1 | no per-cohort value recorded | 0.4219 [0.4001, 0.4409] | 0.4237 [0.4052, 0.4446] | 0.4237 [0.4028, 0.4432] | 0.4237 [0.4028, 0.4432] | +0.0000 | identical |
| Shalem2014 | 3,912 | RS3 Sequence | no per-cohort value recorded | 0.2656 [0.2354, 0.2952] | 0.2658 [0.2363, 0.2950] | 0.2658 [0.2375, 0.2954] | 0.2658 [0.2375, 0.2954] | +0.0000 | identical |
| Shalem2014 | 3,912 | CRISPRon v1 | no per-cohort value recorded | 0.2583 [0.2293, 0.2882] | 0.2593 [0.2294, 0.2907] | 0.2593 [0.2318, 0.2869] | 0.2593 [0.2318, 0.2869] | +0.0000 | identical |
<!-- END run_comparison:cas9_cohorts -->

Paired difference between the two models on identical rows (Run-3).

<!-- BEGIN run_comparison:cas9_paired -->
| Cohort | n | Resampling unit | Δ Spearman, RS3 − CRISPRon (Run-3) [95% CI] | Run-4 copy |
| --- | --- | --- | --- | --- |
| Aguirre2016 | 7,716 | gene cluster | 0.0121 [0.0043, 0.0195] | identical |
| Behan2019 | 6,974 | gene cluster | 0.0431 [0.0241, 0.0634] | identical |
| Chari2015 | 1,129 | guide rows | -0.0392 [-0.0658, -0.0124] | identical |
| Kim2019_test | 518 | guide rows | -0.1080 [-0.1334, -0.0820] | identical |
| Koike-Yusa2014 | 6,666 | gene cluster | -0.0077 [-0.0171, 0.0016] | identical |
| Shalem2014 | 3,912 | gene cluster | 0.0065 [-0.0056, 0.0186] | identical |
<!-- END run_comparison:cas9_paired -->

Comparators taken from the authors' published scores (Run-2, deduplicated panel); not inferred locally.

<!-- BEGIN run_comparison:cas9_comparators -->
| Cohort | n | DeepSpCas9 (author scores) | Rule Set 2 (author scores) |
| --- | --- | --- | --- |
| Aguirre2016 | 7,716 | 0.5256 [0.5091, 0.5422] | 0.4811 [0.4642, 0.4977] |
| Behan2019 | 6,974 | 0.2033 [0.1790, 0.2252] | 0.1565 [0.1337, 0.1805] |
| Chari2015 | 1,129 | 0.4413 [0.3897, 0.4865] | 0.3772 [0.3232, 0.4312] |
| Kim2019_test | 518 | 0.7728 [0.7280, 0.8114] | 0.5803 [0.5153, 0.6421] |
| Koike-Yusa2014 | 6,666 | 0.4076 [0.3888, 0.4286] | 0.3670 [0.3475, 0.3890] |
| Shalem2014 | 3,912 | 0.2622 [0.2352, 0.2929] | 0.2184 [0.1899, 0.2490] |
<!-- END run_comparison:cas9_comparators -->

Within-gene ranking (Run-2, deduplicated panel). Rank loss is the mean absolute within-gene rank difference (lower is better). nDCG@20 is a supplemental metric defined for this evaluation, not the original RS3 endpoint.

<!-- BEGIN run_comparison:cas9_rank_loss -->
| Cohort | Genes | Rank loss: RS3 | Rank loss: CRISPRon | Rank loss: DeepSpCas9 | Rank loss: Rule Set 2 | nDCG@20: RS3 | nDCG@20: CRISPRon | nDCG@20: DeepSpCas9 | nDCG@20: Rule Set 2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Aguirre2016 | 1,440 | 1.074 | 1.093 | 1.117 | 1.186 | 0.932 | 0.931 | 0.927 | 0.923 |
| Behan2019 | 1,429 | 1.311 | 1.361 | 1.387 | 1.450 | 0.895 | 0.890 | 0.886 | 0.881 |
| Koike-Yusa2014 | 1,419 | 1.098 | 1.083 | 1.104 | 1.163 | 0.918 | 0.919 | 0.916 | 0.911 |
| Shalem2014 | 1,136 | 0.926 | 0.939 | 0.936 | 0.975 | 0.916 | 0.912 | 0.914 | 0.912 |
<!-- END run_comparison:cas9_rank_loss -->

### 3. Reading

- **Guide-level evidence only.** The same twelve Cas9 rows that support tasks 001 and 002 are the activity evidence here; they are not an independent benchmark of this task.
- Run-4 equals Run-3 on all twelve rows.
- The two Run-2 columns differ only through row weighting: the source-faithful replay keeps duplicate join keys (27,187 observations) and the deduplicated panel has 26,915. From Run-3 on, the deduplicated panel is primary.
- Within-gene ranking matters for libraries because guides for one gene compete for the same slots: RS3 Sequence has the lowest rank loss in three of the four genome-wide cohorts.
- nDCG@20 is a supplemental metric defined for this evaluation. It is not the original RS3 endpoint and should not be compared with a published nDCG.
- **What is not measured:** library-level essential-gene detection, enrichment, screen power, or target diversity. The published anchors at that level have no local counterpart.
