# Benchmark: Deep mutational engineering benchmark for nanobody affinity maturation and cross-reactivity

**Task ID:** `task_015_vhh_deep_mutational_engineering_cross_reactivity`

**Task:** [Deep mutational engineering benchmark for nanobody affinity maturation and cross-reactivity](../../../tasks/task_015_vhh_deep_mutational_engineering_cross_reactivity/task.md)

## Published results and reference scope

- **Source:** Deep Mutational Engineering of broadly-neutralizing and picomolar affinity nanobodies to accommodate SARS-CoV-1 & 2 antigenic polymorphism, bioRxiv 2021.12.07.471597 (2021), https://doi.org/10.1101/2021.12.07.471597  
  Deep Mutational Engineering applied to VHH72 (initially SARS-CoV-1 specific): two NNK degenerate libraries spanning positions 1-59 and 60-125 screened by yeast-surface display with parental egfp marker for FACS gating; functionality maps with per-position enrichment ratios (most CDR2/CDR3 mutations depleted except few positions e.g. A98, L101; CDR1 positions relatively permissive e.g. T28, E31, Y32; position-dependent enrichment e.g. S57); focused combinatorial libraries restricted to substitutions with enrichment >2 (CDR1 library ~4x10^4 clones, CDR2+CDR3 library ~10^7 clones via Swiftlib); second round with koff-based constraints (1 nM antigen, 2 h, wash, 100 nM excess competitor); five engineered variants (VHH72.6, .65, .66, .71, .76) with 5-8 substitutions each showing double-digit picomolar affinity for Wuhan antigen; common three-amino-acid motif (S57G, T103V, V104W) underlying broad sarbecovirus specificity.
- **Method:** Deep mutational scanning + yeast display + focused combinatorial library design  
  Per-position enrichment functionality maps; library design from enrichment thresholds; koff-constrained selection simulation; cross-reactivity assessment across variant antigens.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_015_vhh_deep_mutational_engineering_cross_reactivity/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_015_vhh_deep_mutational_engineering_cross_reactivity/cross_run/`, each with its own metric definitions and provenance.
