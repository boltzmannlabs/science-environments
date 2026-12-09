# Benchmark: Multi-format bispecific nanobody design benchmark (tandem VHH, diabody, CODV)

**Task ID:** `task_009_multiformat_bispecific_nanobody_design_benchmark`

**Task:** [Multi-format bispecific nanobody design benchmark (tandem VHH, diabody, CODV)](../../../tasks/task_009_multiformat_bispecific_nanobody_design_benchmark/task.md)

## Published results and reference scope

- **Source:** De novo design of monoclonal and bispecific antibodies with OFAntibody, arXiv 2610.09548 (2026), https://arxiv.org/abs/2610.09548  
  All-atom generative framework for de novo monoclonal and bispecific antibody design; arm-aware multi-hotspot routing allows independent specification of hotspot sets for different targets with explicit assignment of each hotspot set to its corresponding antibody binding arm; structural dataset of experimentally resolved ternary complexes with three interacting molecular components; bispecific formats: tandem VHH, diabody and CODV; reference values: hotspot pass rates 94-100% across three evaluated tasks; energy pass rates 60% (diabody), 13% (tandem VHH) and 8% (CODV).
- **Method:** Arm-aware multi-hotspot routing + ternary-complex structural supervision + format-conditioned generation  
  Per-format hotspot satisfaction and energy pass-rate accounting; per-task evaluation tables.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_009_multiformat_bispecific_nanobody_design_benchmark/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_009_multiformat_bispecific_nanobody_design_benchmark/cross_run/`, each with its own metric definitions and provenance.
