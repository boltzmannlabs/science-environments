# Benchmark: Nanobody binding-affinity ranking on a released panel

**Task ID:** `task_006_nanobody_binding_ranking_panel`

**Task:** [Nanobody binding-affinity ranking on a released panel](../../../tasks/task_006_nanobody_binding_ranking_panel/task.md)

## Published results and reference scope

- **Source:** A Unified Dataset for Antibody and Nanobody Design Including Sequence, Structure, and Binding Affinity Data (ANDD), Sci Data (2026), https://doi.org/10.1038/s41597-026-06878-0; released data https://doi.org/10.5281/zenodo.18151718  
  Largest compiled antibody/nanobody binding dataset: 48,683 sequences, 24,941 structures, 12,575 antigen sequences, 9,557 binding pairs; nanobody subset 6,477 with structure and 4,385 with antigen; ANTIPASTI-augmented values for 2,271 pairs must stay labeled as predicted, not measured
- **Method precedent:** AbBiBench, arXiv 2506.04235; AB-Bind, PMC4815335  
  Ranking endpoint methodology: frozen scores before label join, Spearman correlation over a documented common population

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_006_nanobody_binding_ranking_panel/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_006_nanobody_binding_ranking_panel/cross_run/`, each with its own metric definitions and provenance.
