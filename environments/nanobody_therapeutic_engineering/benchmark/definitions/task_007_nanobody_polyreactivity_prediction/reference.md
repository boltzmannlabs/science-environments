# Benchmark: Nanobody polyreactivity prediction from sequence and structure

**Task ID:** `task_007_nanobody_polyreactivity_prediction`

**Task:** [Nanobody polyreactivity prediction from sequence and structure](../../../tasks/task_007_nanobody_polyreactivity_prediction/task.md)

## Published results and reference scope

- **Source:** NbBench: Benchmarking Language Models for Comprehensive Nanobody Tasks, Mach. Learn.: Sci. Technol. 6, 040502 (2025), https://doi.org/10.1088/2632-2153/ade1c8  
  Polyreactivity prediction as one of 8 benchmark tasks; stability and polyreactivity assessed using sequence-only and structure-aware language model embeddings; labeled datasets for polyreactive vs non-polyreactive nanobodies; binary classification with ROC-AUC and F1 metrics.
- **Source:** High-throughput developability assessment of 181 untagged VHH single-domain antibodies, PMC13772841 (2025)  
  181 diverse VHH panel with physicochemical characterization; statistical analyses connect physicochemical properties to sequence features; machine learning models for selected characterization endpoints; polyreactivity against multiple antigens as developability liability.
- **Method:** ESM-2, AbLang2, AntiBERTa2 language model embeddings + classifiers  
  Sequence embedding + MLP binary classifier; structure-aware features (SAP, hydrophobic patches) as auxiliary inputs; per-sample prediction probabilities and confidence intervals.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_007_nanobody_polyreactivity_prediction/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_007_nanobody_polyreactivity_prediction/cross_run/`, each with its own metric definitions and provenance.
