# Benchmark: ML-guided nanobody affinity maturation from yeast-display sorting data

**Task ID:** `task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data`

**Task:** [ML-guided nanobody affinity maturation from yeast-display sorting data](../../../tasks/task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data/task.md)

## Published results and reference scope

- **Source:** Machine learning enables efficient and effective affinity maturation of nanobodies, PNAS (2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC12871374/  
  ML on sequencing data from single selection sorts of affinity-maturation yeast-display campaigns; sparse sequencing data from a single sorting round can predict sequences enriched after multiple rounds; linear models outperform deep neural networks and semi-supervised approaches in ranking validated affinity-enhancing substitutions and are more interpretable; applied to relaxin family peptide receptor 1 (RXFP1) yielding multiple improved binders including 3 sub-nanomolar binders with the best exhibiting ~2500-fold improvement over WT; 58 candidate designs measured, 32 failing to express; selecting based on FACS2 count had superior success rate (87%) vs LR_score (57%) and LR_gibbs (50%); best affinity binder KD 0.18 nM.
- **Method:** Yeast-display sorting + deep sequencing + linear/deep/semi-supervised ranking models  
  Enrichment prediction from sparse sort data; ranking-strategy comparison on validated substitutions; producibility and affinity success-rate accounting.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data/cross_run/`, each with its own metric definitions and provenance.
