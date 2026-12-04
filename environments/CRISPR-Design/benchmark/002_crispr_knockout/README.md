# Task 002: crispr knockout — benchmark evidence

[Task definition](../../tasks/002_crispr_knockout.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

The evaluations below support this task at the component level. They do not
establish full application or experimental validation. Shared evaluations reference
the same execution records and are not independent task replications.

Run history and cross-run comparison (Run-1 to Run-4): [below](#run-history-and-comparison).

| Evaluation | Definition and limitations | Completed report |
| --- | --- | --- |
| RS3 Sequence held-out activity | [Evaluation definition](../002_crispr_knockout/README.md#evaluation-001) | [Report](../../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/REPORT.md) |
| CRISPRon v1 external activity | [Evaluation definition](../002_crispr_knockout/README.md#evaluation-002) | [Report](../../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/REPORT.md) |
| CFD2016 experimentally assayed specificity | [Evaluation definition](../003_crispr_therapeutic-in-vivo/README.md#evaluation-003) | [Report](../../results/benchmarks/003_CFD2016/Run-4_2026-11-12/REPORT.md) |

## Evaluation 001

**RS3 Sequence held-out activity**

### Evaluation definition

Six author-defined activity cohorts; native30nt context and Hsu2013/Chen2013 tracr features. Exact20mer four-model training-union exclusions;23629unique contexts/26915deduplicated dataset observations.

Primary source(s): https://europepmc.org/articles/PMC9448816

### Scientific limits

RS3 Sequence only, not Sequence+Target. Gene-cluster intervals for genomewide cohorts, guide-row intervals otherwise. Original source duplicate-row weighting is a separate retained reproduction, not extra independent observations.

This benchmark evaluates a model endpoint, not a complete design application.

### Captured protocol and execution evidence

The following files are the original execution snapshots under `results/`; they
record inputs, splits, model identity or independent verification where available.

- [model_identity.json](../../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/model_identity.json)
- [source_cohort_protocol.json](../../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/source_cohort_protocol.json)
- [source_replay_protocol.json](../../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/source_replay_protocol.json)

[Completed report](../../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/REPORT.md) · [Registry](../BENCHMARK_RUNS.md)

Original execution recipe: [inference.py](../../scripts/benchmarks/001_RS3_Sequence/inference.py).

## Evaluation 002

**CRISPRon v1 external activity**

### Evaluation definition

Completed native v1 inference on the same six RS3-publication common-exclusion cohorts; exact30nt contexts and native thermodynamic inputs.

Primary source(s): https://europepmc.org/articles/PMC8163799 ; comparator protocol https://europepmc.org/articles/PMC9448816

### Scientific limits

This is the RS3 comparative held-out protocol, not CRISPRon_v0 internal0.80 reproduction or its different<=3mm training-exclusion procedure. No cross-assay universal superiority claim.

This benchmark evaluates a model endpoint, not a complete design application.

### Captured protocol and execution evidence

The following files are the original execution snapshots under `results/`; they
record inputs, splits, model identity or independent verification where available.

- [protocol.json](../../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/protocol.json)

[Completed report](../../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/REPORT.md) · [Registry](../BENCHMARK_RUNS.md)

## Run history and comparison

How this task's evidence evolved across the four benchmark campaigns. Each run states what
changed against the run before it, and a cell is comparable across runs only where the
cohort, endpoint and panel definition match. The full lineage, with the drawback found in
each run, is in the [run registry](../BENCHMARK_RUNS.md). Machine-readable links:
[run_registry.json](../run_registry.json). Every number below:
[run_comparison.csv](../run_comparison.csv).

| Run | Date | What changed for this task | Evidence |
| --- | --- | --- | --- |
| [Run-1](../../execution_history/before_completed_only_20261112T061830Z/benchmark/REPORT_2026-11-10_first-runs.md) | 2026-11-10 | Knockout workflow executed on KIF11 (8,421 windows enumerated; 227 coding-valid guides scored on 6 endpoints). First benchmark run, on the Xiang-2021 cohort. | [Stage-1 record](../../results/002_knockout_gene_disruption/Run-1_2026-11-10/run_record_stage1.json) · [Xiang evaluation](../../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/README.md) |
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/002_knockout/Run-2_2026-11-12/README.md) | 2026-11-12 | Six held-out cohorts with exact-20mer training exclusions replace the single exposed cohort. CFD assayed-site specificity added, under two definitions (V1, then V2). | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/002_knockout/Run-3_2026-11-12/README.md) | 2026-11-12 | Deduplicated Cas9 panel with cluster intervals and paired differences; CFD V2 carried with a recomputed cluster interval. No new inference. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | RS3 Sequence and CFD2016 re-inferred and verified identical to Run-2; CRISPRon v1 carried forward. Three completed evaluations. | [RS3 report](../../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/REPORT.md) · [CRISPRon report](../../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/REPORT.md) · [CFD report](../../results/benchmarks/003_CFD2016/Run-4_2026-11-12/REPORT.md) |

### 1. Published reference

| Benchmark | Published value | Like-for-like? |
| --- | --- | --- |
| RS3 Sequence and CRISPRon v1, six cohorts | As for [task 001](../001_crispr_design_general/README.md#1-published-reference): no per-cohort value recorded for RS3; CRISPRon internal 0.80 and external 0.46–0.68 under its own protocol | Protocol-level / no |
| CFD2016, assayed sites | No matched value. Kaufmann et al. 2026 report ≈ 77% recall at top-500 over 3,827 sites for 14 tools, a different design | No |
| Run-1 cohort: Xiang-2021 TRAP12K | CRISPRon internal 0.80 (own split) and external 0.46–0.68; CRISPOR non-training 0.341–0.436 (Haeussler et al. 2016); Konstantakos independent-data envelope 0.4–0.7 | Context only |

### 2. Results across runs

**Run-1 benchmark (single exposed cohort).** These numbers are not comparable with the six-cohort panel below.

<!-- BEGIN run_comparison:run1_xiang -->
| Endpoint | Spearman ρ [95% CI] | Published context | Training exposure |
| --- | --- | --- | --- |
| RS3 Sequence (Hsu2013 tracr) | 0.5157 [0.5003, 0.5303] | independent-data envelope 0.4-0.7 (Konstantakos 2022) | possibly exposed |
| CRISPRon v1.0 | 0.5039 [0.4887, 0.5189] | internal 0.80 (own split); external 0.46-0.68 | exposed (training library) |
| Rule Set 1 | 0.2224 [0.2044, 0.2395] | non-training 0.341-0.436 (Haeussler 2016) | clean (2014) |
| CRISPRater | 0.0913 [0.0724, 0.1116] | non-training 0.341-0.436 (Haeussler 2016) | clean (2016) |
| *Replicate concordance, D8+dox vs D10+dox* | 0.6149 | label–label agreement; not a predictor ceiling | — |
<!-- END run_comparison:run1_xiang -->

Six-cohort panel, Spearman ρ [95% CI].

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

Comparators taken from the authors' published scores (Run-2, deduplicated panel). DeepSpCas9 and Rule Set 2 were not inferred locally; they are context, not baselines.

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

- **Run-1 to Run-2 is a change of benchmark, not a change of score.** The Xiang-2021 numbers (RS3 0.516, CRISPRon 0.504) come from a different cohort and label condition, and CRISPRon was scored there on its own training library. They should not be read against the six-cohort panel.
- On the six-cohort panel Run-4 equals Run-3 on all twelve rows, and RS3 Sequence and CRISPRon trade places by cohort (three each).
- The two Run-2 columns differ only through row weighting: the source-faithful replay keeps duplicate join keys (27,187 observations) and the deduplicated panel has 26,915. From Run-3 on, the deduplicated panel is primary.
- RS3 Sequence has the lowest within-gene rank loss in three of the four genome-wide cohorts; CRISPRon is lower in Koike-Yusa2014.
- Specificity barely moved between definitions: V1 to V2 shifted average precision from 0.1858 to 0.1860 (three annotated bulges excluded; threshold aligned to the source's ≥ 0.1%). Run-3 and Run-4 recomputed the guide-cluster interval on unchanged scores.
- Recall@500 of 1.0 is panel exhaustion: every tested panel has fewer than 500 sites. It is not genome-wide recall.
- The workflow side is separate from the benchmarks. Run-1 executed the knockout workflow end to end, but only stage-1 outputs were retained; `tests/test_first_run.py` passes 3 of 8 checks on the retained record (see [runtime contracts](../../src/CONTRACTS.md)).
- **What is not established:** knockout outcomes for new guides. The original CRISPRon_v0 split and RS3 Sequence+Target are not reproduced.
