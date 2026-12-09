# Benchmark: FR2-region aggregation-liability assessment and ranking

**Task ID:** `task_002_fr2_aggregation_liability_assessment`

**Task:** [FR2-region aggregation-liability assessment and ranking](../../../tasks/task_002_fr2_aggregation_liability_assessment/task.md)

## Published results and reference scope

- **Source:** Computational Prediction of Single-Domain Immunoglobulin Aggregation Propensities Facilitates Discovery and Humanization of Recombinant Nanobodies, PMC12452744 (2025), https://pmc.ncbi.nlm.nih.gov/articles/PMC12452744/  
  Hypothesizes and develops the conserved FR2 region of VHH domains as a primary determinant of nanobody aggregation potential; sequence-based method based on FR2 characteristics; positions itself as complementary to general tools such as AGGRESCAN3D 2.0, which do not explicitly consider the FR2 contribution
- **Source:** Therapeutic Nanobody Profiler, Commun Biol (2026)  
  Exposed framework-2 tetrad as a nanobody developability liability; CDR3 compactness and tetrad motif identity combined with surface patch analyses
- **Method:** AGGRESCAN3D 2.0, SAP, CamSol, Aggscore method lineage  
  General protein aggregation predictors; must retain their own score definitions and not be merged with FR2-specific scores

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_002_fr2_aggregation_liability_assessment/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_002_fr2_aggregation_liability_assessment/cross_run/`, each with its own metric definitions and provenance.
