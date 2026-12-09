# Benchmark: Nanobody paratope prediction from sequence (token-level binary classification)

**Task ID:** `task_011_nanobody_paratope_prediction_benchmark`

**Task:** [Nanobody paratope prediction from sequence (token-level binary classification)](../../../tasks/task_011_nanobody_paratope_prediction_benchmark/task.md)

## Published results and reference scope

- **Source:** NbBench: Benchmarking Language Models for Comprehensive Nanobody Tasks, Mach. Learn.: Sci. Technol. 6, 040502 (2025), https://doi.org/10.1088/2632-2153/ade1c8  
  Paratope task: identifies which residues in the nanobody are directly involved in antigen binding as sequence labeling; binary label per residue; dataset 851/139/240 train/val/test from SAbDab; metrics AUROC, AUPRC, accuracy, precision, recall, F1; biological impact: paratope insight supports rational nanobody engineering such as affinity improvement via site-directed mutagenesis or redesigning specific binding loops.
- **Method:** Sequence-level protein/antibody language models + token classification heads  
  Per-residue binary labels; AUROC/AUPRC/F1; CDR vs framework breakdown where annotations available.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_011_nanobody_paratope_prediction_benchmark/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_011_nanobody_paratope_prediction_benchmark/cross_run/`, each with its own metric definitions and provenance.
