# Benchmark: Nanobody affinity regression prediction from sequence (Spearman/R2/RMSE/MAE)

**Task ID:** `task_010_nanobody_affinity_regression_prediction`

**Task:** [Nanobody affinity regression prediction from sequence (Spearman/R2/RMSE/MAE)](../../../tasks/task_010_nanobody_affinity_regression_prediction/task.md)

## Published results and reference scope

- **Source:** NbBench: Benchmarking Language Models for Comprehensive Nanobody Tasks, Mach. Learn.: Sci. Technol. 6, 040502 (2025), https://doi.org/10.1088/2632-2153/ae20ec  
  Affinity task: VHH affinity prediction estimates antigen-binding strength from amino acid sequence as regression; data from deep sequencing of phage-displayed nanobody libraries across multiple selection rounds; binding scores computed from relative enrichment of sequences between non-specifically bound and eluted phages in round 4; splits Affinity-seq 8,888/1,302/2,547 and Affinity-score 8,915/1,274/2,548; metrics Spearman, R2, RMSE, MAE; regression tasks proved extremely challenging: best affinity Spearman below 0.20 (IgBert); thermostability highest Spearman ~0.59 (AntiBERTa2-CSSP); no single model consistently outperforms others across all tasks; MMseqs2 70% identity clustering splits with stratified sampling on binned targets for regression tasks.
- **Method:** Frozen/fine-tuned language model embeddings + regression heads  
  Stratified train/val/test splits; Spearman, R2, RMSE, MAE per model; frozen vs fine-tuned comparison.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_010_nanobody_affinity_regression_prediction/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_010_nanobody_affinity_regression_prediction/cross_run/`, each with its own metric definitions and provenance.
