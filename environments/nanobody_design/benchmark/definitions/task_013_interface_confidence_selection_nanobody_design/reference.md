# Benchmark: Interface confidence as a selection criterion for computational nanobody design

**Task ID:** `task_013_interface_confidence_selection_nanobody_design`

**Task:** [Interface confidence as a selection criterion for computational nanobody design](../../../tasks/task_013_interface_confidence_selection_nanobody_design/task.md)

## Published results and reference scope

- **Source:** Benchmarking interface confidence as a selection criterion for computational nanobody design against survivin's BIR-domain groove, bioRxiv 2026.10.04.753929 (2026), https://doi.org/10.1101/2026.10.04.753929  
  200 nanobody loops designed against the survivin BIR-domain groove, 196 co-folded, epitope contact checked in every predicted complex; confidence showed no detectable association with epitope engagement (rho = +0.100, 95% CI -0.04 to +0.24, n=196); highest and lowest confidence quartiles failed alike (odds ratio 0.97, 95% CI 0.41 to 2.26); confidence tracked the run's other confidence estimates (rho = +0.61); twelve-seed replication separated two candidates the criteria had not: one reached the complete epitope in 10 of 12 runs, the other never; across 155 predictions the top-ranked model was no better than one drawn at random from its five (P = 0.610); only 3 of 31 candidates failed on every model; nothing was assayed - in silico candidate only.
- **Method:** Nanobody loop design + co-folding + epitope-contact verification + multi-seed replication  
  Per-candidate epitope-contact verification in predicted complexes; confidence-vs-engagement association statistics; per-seed replication scoring.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_013_interface_confidence_selection_nanobody_design/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_013_interface_confidence_selection_nanobody_design/cross_run/`, each with its own metric definitions and provenance.
