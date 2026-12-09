# Benchmark: Nanobody nativeness scoring for hit selection and humanization

**Task ID:** `task_009_nanobody_humanization_nativeness_scoring`

**Task:** [Nanobody nativeness scoring for hit selection and humanization](../../../tasks/task_009_nanobody_humanization_nativeness_scoring/task.md)

## Published results and reference scope

- **Source:** Assessing antibody and nanobody nativeness for hit selection and humanization with AbNatiV, Nat Mach Intell 5, 589-602 (2023), https://doi.org/10.1038/s42256-023-00778-3  
  AbNatiV: deep learning tool for assessing nativeness of antibodies and nanobodies (likelihood of belonging to distribution of naturally occurring sequences); immune-system-derived antibodies tend to have favourable properties in vivo including long half-life, low reactivity with self-antigens and low toxicity; nativeness score correlates with immunogenicity risk and developability; calibrated on clinical-stage nanobody panels; humanization strategies informed by nativeness scores.
- **Method:** AbNatiV deep learning nativeness scorer  
  Sequence-based nativeness score (log-likelihood under natural distribution); per-residue nativeness contribution; correlation with experimental immunogenicity and developability assays.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_009_nanobody_humanization_nativeness_scoring/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_009_nanobody_humanization_nativeness_scoring/cross_run/`, each with its own metric definitions and provenance.
