# Benchmark: Nanobody epitope binning using sequence, structural and ML similarity measures

**Task ID:** `task_008_nanobody_epitope_binning_by_clustering`

**Task:** [Nanobody epitope binning using sequence, structural and ML similarity measures](../../../tasks/task_008_nanobody_epitope_binning_by_clustering/task.md)

## Published results and reference scope

- **Source:** Benchmarking antibody clustering methods using sequence, structural, and machine learning similarity measures for antibody discovery applications, Front. Mol. Biosci. 11: 1352508 (2024), https://doi.org/10.3389/fmolb.2024.1352508  
  Epitope binning metrics: desirable property is placing antibodies against single epitope in single cluster; MOCM (multiple occupancy consistent clusters members fraction) introduced by Spoendlin et al. 2023; clonotype and paratope clustering outperform embeddings in second place; structural clustering achieved mediocre performance; PTx and OVA dataset parametrizations achieved radically different results showing data-dependency challenge; web app at clap.naturalantibody.com for exploring similarity across sequence, embedding, structural, paratope dimensions.
- **Method:** Sequence alignment, structural alignment (TM-align), language model embeddings, paratope distance clustering  
  Per-method clustering with threshold optimization; MOCM fraction as evaluation metric; per-dataset parametrization sensitivity analysis.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_008_nanobody_epitope_binning_by_clustering/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_008_nanobody_epitope_binning_by_clustering/cross_run/`, each with its own metric definitions and provenance.
