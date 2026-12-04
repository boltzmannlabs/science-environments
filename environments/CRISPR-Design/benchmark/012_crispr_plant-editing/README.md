# Task 012: crispr plant editing — benchmark evidence

[Task definition](../../tasks/012_crispr_plant-editing.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

The task is **inactive** and has **no completed evaluation in the active registry**. Its
only benchmark evidence is a replay of four published model scores against measured indel
frequencies in *Nicotiana benthamiana* (Run-2). That replay uses the authors' scores as
published; it is not fresh inference, not a species adapter, and it does not activate plant
design.

| Evaluation | Status | Latest run | Evidence |
| --- | --- | --- | --- |
| *N. benthamiana* assay-matched author-score replay | author-score replay; not in the completed-only registry | Run-2_2026-11-12 | [Run-2 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/012_plant-editing/Run-2_2026-11-12/README.md) · [Run-3 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/012_plant-editing/Run-3_2026-11-12/README.md) · [Run history](#run-history-and-comparison) |

## Evaluation 012

***N. benthamiana* assay-matched author-score replay** — numbered by task; this is not an
entry in the completed-only registry.

### Evaluation definition

Spearman correlation between four prespecified published score columns (CRISPRon,
CRISPick/Doench2022, DeepHF, DeepSpCas9) and mean in-planta indel frequencies, for 52 guides
in two datasets of 20 and 32 guides. Labels are the original plant measurements; no
mammalian phenotype is substituted and no integrated score is formed. 1,000 guide-row
bootstraps; the small guide numbers and gene clustering limit interpretation.

Primary source(s): https://doi.org/10.1007/s00299-026-03820-x

### Scientific limits

Author scores reused as published artifacts. The native plant sequence context, scaffold and
reference adapter were not reconstructed, so this is not a test of any model on plant
targets. It does not activate a generic plant design workflow.

### Captured protocol and execution evidence

The following files are the original execution snapshots retained in the historical
archive.

- [plant_metric_replay.json](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/plant_metric_replay.json)
- [plant_validation_status.json](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/plant_validation_status.json)

Original execution scripts:
[replay_plant_assay_metrics.py](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/replay_plant_assay_metrics.py)
and [probe_plant_assay_workbook.py](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/probe_plant_assay_workbook.py).

## Run history and comparison

| Run | Date | What changed for this task | Evidence |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | Not covered. | — |
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/012_plant-editing/Run-2_2026-11-12/README.md) | 2026-11-12 | Author-score replay executed on 52 guides in two cohorts. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/012_plant-editing/Run-3_2026-11-12/README.md) | 2026-11-12 | No new value: the Run-2 replay was retained. Status unchanged. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | Not admitted to the completed-only registry: an author-score replay is not a native model evaluation. The task remains inactive. | [Registry](../BENCHMARK_RUNS.md) |

### 1. Published reference

The source publication (doi:10.1007/s00299-026-03820-x) reports the same four model scores
against the same plant measurements. This repository records no separate published
correlation value for it, so no difference against a published number is computed; the
comparison below is between models and between the two cohorts.

### 2. Results across runs

<!-- BEGIN run_comparison:plant -->
| Dataset | Guides | Model (author scores) | Spearman ρ [95% CI] (Run-2; retained in Run-3) |
| --- | --- | --- | --- |
| 1 | 20 | CRISPRon | 0.8537 [0.5828, 0.9564] |
| 1 | 20 | CRISPick_Doench2022 | 0.8767 [0.6363, 0.9650] |
| 1 | 20 | DeepHF | 0.8872 [0.6659, 0.9756] |
| 1 | 20 | DeepSpCas9 | 0.8331 [0.5851, 0.9393] |
| 2 | 32 | CRISPRon | 0.5064 [0.1960, 0.7366] |
| 2 | 32 | CRISPick_Doench2022 | 0.5286 [0.2068, 0.7532] |
| 2 | 32 | DeepHF | 0.4644 [0.1599, 0.6930] |
| 2 | 32 | DeepSpCas9 | 0.4916 [0.1598, 0.7290] |
<!-- END run_comparison:plant -->

### 3. Reading

- There is one measurement, retained across runs. With 20 and 32 guides the intervals are
  wide (about 0.31–0.37 across in dataset 1 and 0.53–0.57 in dataset 2), and the two cohorts
  disagree in level: every model scores higher on dataset 1 (ρ 0.83–0.89) than on dataset 2
  (ρ 0.46–0.53).
- No model is uniformly ahead across both cohorts, and the intervals of the four models
  overlap within each cohort, so the replay does not rank them.
- These are mammalian-trained scores against plant measurements, shown as the authors
  published them. They are not evidence that any model transfers to plant targets, which is
  why the task stays inactive.
- Unblocking design requires the activation conditions in the
  [task definition](../../tasks/012_crispr_plant-editing.md): a versioned species reference
  and annotation, a validated species activity model or an explicit rules-only mode, and a
  species-specific off-target policy.

No experimental validation; `best_design=null`. Task result record:
[Run-2_2026-11-12](../../results/012_plant_genome_editing/Run-2_2026-11-12/REPORT.md).
