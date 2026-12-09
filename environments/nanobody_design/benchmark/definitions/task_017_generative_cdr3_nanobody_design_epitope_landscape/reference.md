# Benchmark: Deep generative CDR3 nanobody design with epitope landscape profiling

**Task ID:** `task_017_generative_cdr3_nanobody_design_epitope_landscape`

**Task:** [Deep generative CDR3 nanobody design with epitope landscape profiling](../../../tasks/task_017_generative_cdr3_nanobody_design_epitope_landscape/task.md)

## Published results and reference scope

- **Source:** Computational nanobody design through deep generative modeling and epitope landscape profiling, Comput Struct Biotechnol J (2025), https://doi.org/10.1016/j.csbj.2025.07.052  
  AiCDR model with dual external guiders enhancing sequence naturalness and diversity in CDR3 generation; approximately 10,000 CDR3 sequences generated; structure-based docking revealed nanobody binding hotspots enriched in functional epitopes across six representative targets; two nanobodies predicted to target Omicron RBD experimentally validated to neutralize SARS-CoV-2 in vitro.
- **Method:** Deep generative CDR3 modeling + structure-based docking + hotspot profiling  
  Per-target hotspot maps from docking; CDR3 repertoire naturalness and diversity metrics; experimental-validation cross-checks where available.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_017_generative_cdr3_nanobody_design_epitope_landscape/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_017_generative_cdr3_nanobody_design_epitope_landscape/cross_run/`, each with its own metric definitions and provenance.
