# Benchmark: Same target pair across multiple nanobody formats (joint multi-interface design)

**Task ID:** `task_005_multi_interface_format_comparison`

**Task:** [Same target pair across multiple nanobody formats (joint multi-interface design)](../../../tasks/task_005_multi_interface_format_comparison/task.md)

## Published results and reference scope

- **Source:** OFAntibody: De novo design of monoclonal and bispecific antibodies, arXiv 2610.09548 (2026), https://arxiv.org/abs/2610.09548  
  Four evaluation metrics: Hotspot Pass Rate (both interfaces satisfy hotspot constraints; per-interface coverage >60%; min Ca-to-arm-atom distance <9 A), CDR Interaction Pass Rate (format-specific CDR-antigen distance criteria, all arms simultaneously), Geometry Pass Rate (hotspot + CDR criteria without severe clashes), Energy Pass Rate (both arms <= reference Rosetta interface energy); reported hotspot pass 94-100%, average hotspot coverage 96.79%, CDR interaction 69%/10%/68% and energy 60%/13%/8% across EGFRx CD3 (diabody, PDB 9IP8), CD28x CD3 (CODV-like, PDB 6O8D) and EGFR 7D12xEgA1 (tandem VHH)
- **Method:** RFantibody and BoltzGen nanobody generation lineage  
  Structure-conditioned nanobody generation with declared scaffolds and editable positions; multichain inputs require explicit head assignment

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_005_multi_interface_format_comparison/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_005_multi_interface_format_comparison/cross_run/`, each with its own metric definitions and provenance.
