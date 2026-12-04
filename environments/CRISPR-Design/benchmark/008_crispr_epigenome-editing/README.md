# Task 008: crispr epigenome editing — benchmark evidence

[Task definition](../../tasks/008_crispr_epigenome-editing.md) · [Benchmark registry](../BENCHMARK_RUNS.md)

This task is **blocked at the benchmark endpoint in every run**. No matched functional
measurement of durable silencing has been evaluated, so there is no number to report and no
entry in the completed-only registry. The design rules themselves are literature anchors
(Nuñez et al. 2021), not locally validated performance.

| Evaluation | Status | Latest run | Evidence |
| --- | --- | --- | --- |
| CRISPRoff durable-silencing endpoint | blocked — no matched functional labels or predictor adapter | none in Run-1 to Run-4 | [Run-2 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/008_epigenome-editing/Run-2_2026-11-12/README.md) · [Run-3 record](../../execution_history/before_completed_only_20261112T061830Z/benchmark/008_epigenome-editing/Run-3_2026-11-12/README.md) · [Run history](#run-history-and-comparison) |

## Evaluation 008

**CRISPRoff durable-silencing endpoint** — numbered by task; this is not an entry in the
completed-only registry.

### Evaluation definition

The endpoint that would be evaluated is per-guide durable repression: methylation or
silencing measured for individual guides and joined to a predictor. What exists locally is
context only — a PCSK9 example with enumeration, TSS and CpG annotation. CpG count is not
methylation efficacy, and a nuclease activity score is not an acceptable substitute.

Primary source(s): https://europepmc.org/articles/PMC8376083 (data: GEO GSE168012)

### Scientific limits

No matched functional labels and no matched predictor adapter. Silencing durability and
methylation maintenance are experimental endpoints and are never predicted here; no
methylation model exists and none is approximated.

### Captured protocol and execution evidence

- [Diagnostic and epigenetic data manifest](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/manifests/diagnostic_epigenetic_data_manifest.json) — what was retrieved and what was not

## Run history and comparison

| Run | Date | What changed for this task | Evidence |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | Not covered. | — |
| [Run-2](../../execution_history/before_completed_only_20261112T061830Z/benchmark/008_epigenome-editing/Run-2_2026-11-12/README.md) | 2026-11-12 | Blocked. Series-level metadata for GSE168012 was retrieved, but per-guide functional labels bound to a predictor were not obtained. No evaluation executed. | [Campaign report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) |
| [Run-3](../../execution_history/before_completed_only_20261112T061830Z/benchmark/008_epigenome-editing/Run-3_2026-11-12/README.md) | 2026-11-12 | Still blocked. The measured-label audit confirmed the blocker and did not substitute another endpoint. | [Comparison report](../../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) |
| Run-4 | 2026-11-12 | Still blocked. A BioStudies request for E-GEOD-168012 returned HTTP 404; the GEO series metadata was retrieved again, but no matched functional labels or predictor adapter were obtained. Not admitted. | [Attempt record](../BENCHMARK_RUNS.md#run-4-completed-only-publication-with-fresh-native-inference-retries) |

### 1. Published reference

Nuñez et al. 2021 (*Cell* 184:2503; PMC8376083; GSE168012): a tiling design of roughly
116,000 sgRNAs across 520 genes plus a 21,378-element genome-wide screen, from which three
design rules derive (±500 bp window around the TSS; nucleosome-depleted regions; functional
CpG density). These are design rules with qualitative support, not a per-guide benchmark
value that a local run could be compared against.

### 2. Results across runs

No measurement exists in any run, so there is no comparison table. Three runs each
recorded the same blocker rather than reporting a proxy.

### 3. Reading

- The blocker is a missing dataset-and-adapter pair, not a failed model: durable-repression
  and methylation labels per guide were never obtained in a form that could be joined to a
  predictor.
- No alternate endpoint was invented to clear the blocker in Run-2, Run-3 or Run-4.
- Unblocking requires: per-guide functional labels from GSE168012 or an equivalent source,
  and a matched predictor adapter. Until then the three design rules remain literature
  anchors.
- Proxy-activity disclosure still applies to any design output: CRISPick CRISPRi-class
  activity is the declared proxy, with the caveat that CRISPRi is not CRISPRoff.

No experimental validation; `best_design=null`. Task result record:
[Run-2_2026-11-12](../../results/008_epigenome_editing/Run-2_2026-11-12/REPORT.md).
