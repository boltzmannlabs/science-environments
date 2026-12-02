# Benchmark: PD-1: Pembrolizumab and Sasanlimab Binding-Retention Prediction

**Task ID:** `task_021_abdesign_antibody_binding_retention`

**Task:** [PD-1: Pembrolizumab and Sasanlimab Binding-Retention Prediction](../../../tasks/monoclonal_antibody_design/task_021_abdesign_antibody_binding_retention.md)

**Document role:** Published computational reference; calculated task results belong in a future `comparison.md`.

## Target and Published Comparison Scope

**Task target:** Human PD-1. **Reference parents:** Pembrolizumab (5GGS) and sasanlimab (6XKR).

**Published scope below:** The original AbDesign paper's cross-target discussion summaries. They are not separate numerical results for either PD-1 parent.

## Paper-Reported Computational Results

**Source:** [AbDesign, mAbs 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12520099/), Discussion; computational evaluations in Figures 6–7 and 12 and Supplementary Tables S1–S2/S5.

| Published method comparison | Metric | Reported summary | Source scope |
| --- | --- | --- | --- |
| DSMBind, Binding-DDG-predictor and RDE-PPI, collective summary | Spearman ρ | ≈ 0.0–0.1 | Generalization to AbDesign |
| FoldX | Pearson R | ≈ 0.3–0.5 | AbDesign comparison described in the Discussion |

The approximation signs and ranges are retained from the paper's prose; they are not exact coefficients for individual models, preparations or PD-1 antibodies.

## Metric Definitions and Comparison Rules

- The paper evaluates Pearson and Spearman correlations against parent-normalized ELISA binding-retention ratios.
- Figures 6 and 7 distinguish per-PDB correlation distributions from pooled correlations.
- Preserve the source sign reversal between binding-retention labels and predicted ΔΔG.
- Keep structural preparation and parent identity explicit. Compare new PD-1 results with matching 5GGS/6XKR records; do not use these cross-target ranges as parent-specific thresholds.
