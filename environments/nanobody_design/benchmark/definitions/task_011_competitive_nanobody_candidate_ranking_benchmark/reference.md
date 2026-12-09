# Benchmark: Competitive nanobody candidate ranking benchmark (13 tasks, 12 targets)

**Task ID:** `task_011_competitive_nanobody_candidate_ranking_benchmark`

**Task:** [Competitive nanobody candidate ranking benchmark (13 tasks, 12 targets)](../../../tasks/task_011_competitive_nanobody_candidate_ranking_benchmark/task.md)

## Published results and reference scope

- **Source:** De novo design of monoclonal and bispecific antibodies with OFAntibody, arXiv 2610.09548 (2026), https://arxiv.org/abs/2610.09548  
  Nanobody design benchmark of 13 design tasks across 12 targets covering viral antigens (SARS-CoV-2 RBD, SARS-CoV-2 Core, influenza HA), soluble inflammatory factors (TNFα, TSLP, IL-33), cancer-immunotherapy targets (HER2, EGFR, PD-L1), coagulation target VWF-A1, and membrane proteins/immune receptors (CCR8, NKp30, LGR4); predefined hotspot constraints and four VHH structural frameworks per task; competitive ranking strategy where candidates from all methods are evaluated jointly rather than independently; reference values: OFAntibody Top-5 enrichment 41.5% (5.39-fold over RFantibody), average rank 270.3 vs 301.8 and median rank 250 vs 300 for RFantibody.
- **Method:** IgGM, BoltzGen, PPIFlow, RFantibody, AnewOmni comparison lineage  
  Joint candidate pool per target; unified scoring; Top-K enrichment and rank statistics as primary metrics.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_011_competitive_nanobody_candidate_ranking_benchmark/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_011_competitive_nanobody_candidate_ranking_benchmark/cross_run/`, each with its own metric definitions and provenance.
