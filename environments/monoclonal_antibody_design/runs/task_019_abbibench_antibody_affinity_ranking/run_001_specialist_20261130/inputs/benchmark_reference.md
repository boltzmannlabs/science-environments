# Benchmark: Angiopoietin-2 / 5A12: Antibody Binding-Enrichment Ranking

**Task ID:** `task_019_abbibench_antibody_affinity_ranking`

**Task:** [Angiopoietin-2 / 5A12: Antibody Binding-Enrichment Ranking](../../../tasks/monoclonal_antibody_design/task_019_abbibench_antibody_affinity_ranking.md)

**Document role:** Published computational reference; calculated task results belong in a future `comparison.md`.

## Target and Published Comparison Scope

**Target:** Human Ang2 (ANGPT2). **Reference antibody:** 5A12. **Assay:** `5a12_ang2`. **Structure:** 4ZFG.

The numerical comparison below uses this specific assay's log-enrichment endpoint.

## Paper-Reported Computational Results

**Source:** [AbBiBench manuscript v3, Figure 3a](https://arxiv.org/pdf/2506.04235v3#page=7), `5a12_ang2` row. Assay and metric definitions: Table 1 and Sections 3.3/3.6.

| Method | Spearman ρ ↑ |
| --- | --- |
| ProteinMPNN | 0.13 |
| ESM-IF1 | 0.13 |
| AntiFold | 0.18 |

Values retain the two-decimal annotations printed in Figure 3a. These are assay-specific correlations, not the equal-assay averages in Figure 3b.

## Metric Definitions and Comparison Rules

- Spearman ρ compares computational scores with experimental log enrichment within the Ang2 assay.
- Preserve the paper's label transformation, score direction, variant population and valid-score coverage.
- Keep the Ang2 and VEGF assays of 5A12 separate.
- The paper's fivefold Precision@k applies to eligible direct-Kd assays. It does not supply a fivefold-Kd benchmark for this enrichment panel.
- Source experimental labels evaluate frozen predictions; they are not computational predictions of measured affinity.
