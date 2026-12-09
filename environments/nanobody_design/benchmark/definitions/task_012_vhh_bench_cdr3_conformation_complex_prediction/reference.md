# Benchmark: VHH-Bench: nanobody-antigen complex prediction across CDR3 conformations

**Task ID:** `task_012_vhh_bench_cdr3_conformation_complex_prediction`

**Task:** [VHH-Bench: nanobody-antigen complex prediction across CDR3 conformations](../../../tasks/task_012_vhh_bench_cdr3_conformation_complex_prediction/task.md)

## Published results and reference scope

- **Source:** VHH-Bench: A Benchmarking Framework for Evaluating Nanobody-Antigen Complex Predictions Across CDR3 Conformations, 2026, https://github.com/haiboyugroup/VHH-Bench (ResearchGate 416598590)  
  Benchmark dataset of 92 nanobody-antigen complexes from SAbDab classified into CDR3 conformational categories: kinked (N=57) and extended (N=24), with extended further split into concave/convex/loop; kinked nanobodies possess longer CDR3 loops than extended (means ~15 vs ~11 residues); six deep-learning predictors evaluated (AlphaFold3, Boltz-2, Chai-1, ESMFold2, HF3, Protenix-v2); error increases with CDR3 length consistent with greater conformational flexibility of longer loops; CDR3 length not a major determinant of docking accuracy; evaluation metrics include DockQ, ipTM, RMSD and CDR3-specific analysis.
- **Method:** ANARCI-based CDR3 conformation classification + structure prediction + evaluation pipeline  
  Structures classified as kinked/extended then concave/convex/loop; per-category prediction with single random seed per complex; evaluation organized by prediction method and structural category.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_012_vhh_bench_cdr3_conformation_complex_prediction/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_012_vhh_bench_cdr3_conformation_complex_prediction/cross_run/`, each with its own metric definitions and provenance.
