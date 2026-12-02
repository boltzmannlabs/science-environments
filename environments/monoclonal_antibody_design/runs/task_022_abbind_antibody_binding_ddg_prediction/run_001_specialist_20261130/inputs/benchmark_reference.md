# Benchmark: HER2 / Trastuzumab: Antibody Mutation ΔΔG Prediction

**Task ID:** `task_022_abbind_antibody_binding_ddg_prediction`

**Task:** [HER2 / Trastuzumab: Antibody Mutation ΔΔG Prediction](../../../tasks/monoclonal_antibody_design/task_022_abbind_antibody_binding_ddg_prediction.md)

**Document role:** Published computational reference; calculated task results belong in a future `comparison.md`.

## Target and Published Comparison Scope

**Task case:** Human HER2–trastuzumab, PDB 1N8Z.

**Published population:** The original AB-Bind evaluation. The results below are dataset-level comparisons, not individual 1N8Z baseline values.

## Paper-Reported Computational Results

**Source:** [Sirin et al., AB-Bind](https://pmc.ncbi.nlm.nih.gov/articles/PMC4815335/), Results; [original abstract](https://pubmed.ncbi.nlm.nih.gov/26473627/).

| Method | Computational metric | Published value | Exact scope |
| --- | --- | --- | --- |
| FoldX | Pearson r | 0.34 | Predicted versus observed binding ΔΔG in the original evaluation |
| STATIUM | ROC-AUC | 0.81 | 527 mutants with strict \|ΔΔG\| > 1.0 kcal/mol |
| FoldX | ROC-AUC | 0.87 | Same high-effect subset |
| Discovery Studio | ROC-AUC | 0.88 | Same high-effect subset |

Values retain the paper's reported precision. ROC-AUC distinguishes affinity-improving from affinity-weakening mutations under the stated subset definition.

## Metric Definitions and Comparison Rules

- Use ΔΔG = ΔG_mutant − ΔG_parent; negative values indicate improved binding.
- Pearson r compares predicted and observed ΔΔG on matched source records.
- Preserve method coverage, mutation identities, source assay records and effect-size filters.
- For a new HER2-only comparison, report the exact evaluated population. Dataset-wide AUC values do not transfer to a single target; ROC-AUC requires both outcome classes.
