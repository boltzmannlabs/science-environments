# Task 006: crispr prime editing — benchmark evidence

[Task definition](../../tasks/006_crispr_prime-editing.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

The evaluations below support this task at the component level. They do not
establish full application or experimental validation. Shared evaluations reference
the same execution records and are not independent task replications.

Run history and cross-run comparison (Run-1 to Run-4): [below](#run-history-and-comparison).

| Evaluation | Definition and limitations | Completed report |
| --- | --- | --- |
| PRIDICT2.0 published grouped OOF outcomes | [Evaluation definition](../006_crispr_prime-editing/README.md#evaluation-005) | [Report](../../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/REPORT.md) |
| DeepPrime base fixed test | [Evaluation definition](../006_crispr_prime-editing/README.md#evaluation-006) | [Report](../../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/REPORT.md) |

## Evaluation 005

**PRIDICT2.0 published grouped OOF outcomes**

### Evaluation definition

Original Library-Diverse group-fold assignments,matching cell heads and missing-label exclusions;two source model families averaged within the single held-out fold only. Original workbook fold IDs independently matched with zero mismatches.

Primary source(s): https://europepmc.org/articles/PMC7617539

### Scientific limits

Complete base-pretraining library overlap not audited. Intended and unintended edit fractions are separate endpoints; unintended-edit prediction is not purity validation. No PE3nick-design or all-editor transfer claim.

This benchmark evaluates a model endpoint, not a complete design application.

### Captured protocol and execution evidence

The following files are the original execution snapshots under `results/`; they
record inputs, splits, model identity or independent verification where available.

- [fold_identity.json](../../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/fold_identity.json)
- [protocol.json](../../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/protocol.json)
- [published_split_concordance.json](../../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/published_split_concordance.json)

[Completed report](../../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/REPORT.md) · [Registry](../BENCHMARK_RUNS.md)

Original execution recipe: [inference.py](../../scripts/benchmarks/005_PRIDICT2/inference.py).

## Evaluation 006

**DeepPrime base fixed test**

### Evaluation definition

OriginalHEK293T/PE2/conventional-scaffold fixed test n28883against259910trainingrows;zero exact-input and74nt-target overlaps. Native74nt/24numeric inputs,source mean/std and5checkpoint ensemble.

Primary source(s): https://github.com/hkimlab/DeepPrime

### Scientific limits

Only this matched editor/cell/scaffold condition evaluated;author-provided upstreamDeepSpCas9 feature retained,not substituted. No unintended-edit or purity conclusion.

This benchmark evaluates a model endpoint, not a complete design application.

### Captured protocol and execution evidence

The following files are the original execution snapshots under `results/`; they
record inputs, splits, model identity or independent verification where available.

- [model_identity.json](../../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/model_identity.json)
- [native_metrics.json](../../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/native_metrics.json)
- [protocol.json](../../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/protocol.json)

[Completed report](../../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/REPORT.md) · [Registry](../BENCHMARK_RUNS.md)

Original execution recipe: [inference.py](../../scripts/benchmarks/006_DeepPrime_PE2/inference.py).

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
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/006_prime-editing/Run-2_2026-11-12/README.md) | 2026-11-12 | PRIDICT2.0 grouped out-of-fold evaluation and the DeepPrime official fixed test executed with fresh inference. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/006_prime-editing/Run-3_2026-11-12/README.md) | 2026-11-12 | Metrics re-executed on retained predictions with cluster-aware intervals. No new inference. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | Both models re-inferred natively and verified identical to Run-2. Entered the completed-only registry. | [PRIDICT2 report](../../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/REPORT.md) · [DeepPrime report](../../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/REPORT.md) |

### 1. Published reference

| Benchmark | Published value | Like-for-like? |
| --- | --- | --- |
| PRIDICT2.0, Library-Diverse intended editing | ρ = 0.91 HEK293T (n = 22,619) and 0.81 K562 (n = 22,752), grouped five-fold cross-validation (Mathis et al., Nat Biotechnol 2024, PMC7617539, Fig. 1o–p) | Matched: same cohorts, same design |
| DeepPrime base, HEK293T/PE2 fixed test | No matched value recorded; the paper (Yu et al. 2023) is recorded as a breadth standard | None |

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

### 3. Reading

- **Both models are stable across runs.** Run-4 equals Run-3 exactly; its point estimates equal Run-2's, with cluster-aware intervals in place of Run-2's row-level ones.
- PRIDICT2.0 reproduces its matched published reference to within rounding: 0.004 below the paper's 0.91 in HEK293T and 0.002 below 0.81 in K562. Source fold assignments matched the published workbook with zero mismatches.
- DeepPrime scores ρ 0.861 [0.857, 0.866] on the official fixed test (n = 28,883; zero exact-input and 74-nt target overlap with training).
- One reporting difference between runs: Run-2 also recorded the unedited fraction (ρ 0.889 HEK293T, 0.715 K562); Run-3 and Run-4 carry intended and unintended only.
- Intended and unintended endpoints are separate and never blended. The unintended-edit score is not purity.
- **What this does not establish:** other cell lines or PE systems, PE3/PE3b nicking-guide design, or all-edit genotype outcomes. Full pretraining overlap for PRIDICT2.0 is not audited.
