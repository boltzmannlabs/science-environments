# Task 005: crispr base editing — benchmark evidence

[Task definition](../../tasks/005_crispr_base-editing.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

The evaluations below support this task at the component level. They do not
establish full application or experimental validation. Shared evaluations reference
the same execution records and are not independent task replications.

Run history and cross-run comparison (Run-1 to Run-4): [below](#run-history-and-comparison).

| Evaluation | Definition and limitations | Completed report |
| --- | --- | --- |
| BE-Hive BE4 any-edit efficiency | [Evaluation definition](../005_crispr_base-editing/README.md#evaluation-004) | [Report](../../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/REPORT.md) |

## Evaluation 004

**BE-Hive BE4 any-edit efficiency**

### Evaluation definition

Native released HEK293T/BE4 regressor;9975measured external-library any-edit efficiency labels;known training20mer/31nt contexts excluded. Source-used31nt feature encoding independently matched to native featurizer without fabricated flanks.

Primary source(s): https://europepmc.org/articles/PMC7384975

### Scientific limits

BE4,notBE4max. Target is normalizedlogit any-edit efficiency,not intended-edit purity or genotype distribution. Original internal tuning membership/whole-gene exclusion not fully available. Weak transfer performance is retained.

This benchmark evaluates a model endpoint, not a complete design application.

### Captured protocol and execution evidence

The following files are the original execution snapshots under `results/`; they
record inputs, splits, model identity or independent verification where available.

- [fresh_metric.json](../../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/fresh_metric.json)
- [model_identity.json](../../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/model_identity.json)
- [protocol.json](../../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/protocol.json)

[Completed report](../../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/REPORT.md) · [Registry](../BENCHMARK_RUNS.md)

Original execution recipe: [inference.py](../../scripts/benchmarks/004_BEHive_BE4/inference.py).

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
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/005_base-editing/Run-2_2026-11-12/README.md) | 2026-11-12 | BE-Hive BE4 evaluated with fresh inference on an external library, with known training contexts excluded. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/005_base-editing/Run-3_2026-11-12/README.md) | 2026-11-12 | Metrics re-executed on retained predictions. No new inference. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | BE-Hive re-inferred natively and verified identical to Run-2. Entered the completed-only registry. | [BE-Hive report](../../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/REPORT.md) |

### 1. Published reference

| Benchmark | Published value | Like-for-like? |
| --- | --- | --- |
| BE-Hive BE4, external library | R ≈ 0.7 for efficiency on the paper's internal split (Arbab et al. 2020, PMC7384975) | No: different split and endpoint. The endpoint here is normalized logit any-edit efficiency |

### 2. Results across runs

BE-Hive BE4, external-library transfer. Spearman ρ [95% CI].

<!-- BEGIN run_comparison:behive -->
| Cohort | n | Published | Run-2 | Run-3 | Run-4 | Δ Run-4 − Run-2 | Run-4 vs Run-3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| HEK293T BE4 external disease library | 9,975 | R ≈ 0.7 on the paper's internal split (not like-for-like) | 0.1658 [0.1459, 0.1846] | 0.1658 [0.1461, 0.1855] | 0.1658 [0.1461, 0.1855] | +0.0000 | identical |
| same (Pearson r, Run-2) | 9,975 | — | 0.1764 [0.1563, 0.1964] | not reported | not reported | — | — |
<!-- END run_comparison:behive -->

### 3. Reading

- The result is the same in every run: ρ 0.166 [0.146, 0.186], Pearson r 0.176. It is stable, and it is weak.
- This is an external-transfer test: the model was trained on a 12k-character library and scored on a separate disease-focused library, with known training contexts excluded. It measures any-edit efficiency, not intended-edit purity and not the bystander genotype distribution, and the editor is BE4, not BE4max.
- **Do not use this as a validated ranker for BE4max correction or purity.** The bystander-genotype held-out evaluation has not been run.
- No later run improved on this number. Run-3 and Run-4 show that it reproduces; neither changes it.
- No neutral cross-tool base-editing benchmark exists, so no other model is compared on the same rows.
