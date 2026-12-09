# Benchmark: Nanobody type classification (VHH vs VNAR vs synthetic sdAb) with language model embeddings

**Task ID:** `task_009_vhh_nanobody_type_classification`

**Task:** [Nanobody type classification (VHH vs VNAR vs synthetic sdAb) with language model embeddings](../../../tasks/task_009_vhh_nanobody_type_classification/task.md)

## Published results and reference scope

- **Source:** NbBench: Benchmarking Language Models for Comprehensive Nanobody Tasks, Mach. Learn.: Sci. Technol. 6, 040502 (2025), https://doi.org/10.1088/2632-2153/ae20ec  
  First comprehensive benchmark suite for nanobody representation learning spanning 8 biologically meaningful tasks across 9 datasets; nanobody type classification (VHH, VNAR, etc.) as one downstream task; evaluates 10+ baselines from ESM-2, ProtBert, AbLang, AntiBERTy, AntiBERTa2, IgBERT, NanoBERT, VHHBERT; clustering-based data splits; ESM-2 650M and AbLang-H show strong performance; nanobody-specific models (NanoBERT, VHHBERT) underexplored and lack unified benchmark.
- **Method:** Language model embedding + MLP classifier pipeline  
  Nanobody sequence encoded with [CLS] token from final layer; fixed-length embedding passed through MLP for classification; clustering-based train/test splits to assess generalization.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_009_vhh_nanobody_type_classification/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_009_vhh_nanobody_type_classification/cross_run/`, each with its own metric definitions and provenance.
