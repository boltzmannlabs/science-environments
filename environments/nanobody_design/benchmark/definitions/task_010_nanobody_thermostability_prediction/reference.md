# Benchmark: Nanobody melting temperature (Tm) prediction from sequence

**Task ID:** `task_010_nanobody_thermostability_prediction`

**Task:** [Nanobody melting temperature (Tm) prediction from sequence](../../../tasks/task_010_nanobody_thermostability_prediction/task.md)

## Published results and reference scope

- **Source:** TEMPRO: nanobody melting temperature estimation model using transfer learning and protein language models, Sci Rep 14, 7010 (2024), https://doi.org/10.1038/s41598-024-70101-6  
  NbThermo dataset with experimentally measured Tm values for nanobody sequences; pre-trained ESM_15B parameter performs best prediction in estimating Tm of nanobody sequences not included in training; transfer learning from general protein language models to nanobody-specific Tm prediction; correlation coefficient and regression metrics reported for held-out test sets.
- **Method:** ESM-2, ProtBert, AbLang2 protein language model lineage  
  Sequence embedding + regression head for Tm prediction; retains correlation coefficient, MSE and per-sample prediction errors; structure-aware vs sequence-only comparison.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_010_nanobody_thermostability_prediction/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_010_nanobody_thermostability_prediction/cross_run/`, each with its own metric definitions and provenance.
