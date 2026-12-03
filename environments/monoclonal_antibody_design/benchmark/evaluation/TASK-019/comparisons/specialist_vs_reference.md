# Task 19: Antibody specialist vs reference — abbibench antibody affinity ranking

[Published reference and metric definitions](../../../definitions/TASK-019/reference.md).

[Antibody specialist vs reference](specialist_vs_reference.md)

## Best verified specialist results

Ang2/5A12 ranking, 943 mutants: Spearman rho 0.10248 ProteinMPNN, 0.12126 ESM-IF1, 0.17513 AntiFold; source rows 0.13, 0.13, 0.18.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_proteinmpnn_esmif1_20261129_110247_80cea0 | specialist | completed | scientific record | [config](../../../../config/tasks/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0.json) · [results](../../../../results/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

## Calculated comparison — Ang2 / 5A12 binding-enrichment ranking (task_019 run_001_subagent_20261129T105945Z)

### Comparison scope

Assay: AbBiBench `5a12_ang2` only. Endpoint: Spearman ρ of a frozen computational
score against source log enrichment. Population: 943 eligible matched mutants
(the WT parent control was scored but excluded). Dataset revision
`faf24605f72dbc9e76c3c4cbf3f944e94394a1c3`; 944 downloaded rows, 944 finite scores
per method, 943 matched. No second logarithm and no sign flip were applied to the
source labels.

### Results by run

| Run | Method | Computed ρ (n=943) | Bootstrap 95% CI | Source-reported ρ (Fig 3a) | Basis |
| --- | --- | ---: | --- | ---: | --- |
| run_001_subagent_20261129T105945Z | ProteinMPNN | 0.1025 | 0.0355 – 0.1703 | 0.13 | computed vs source_reported |
| run_001_subagent_20261129T105945Z | ESM-IF1 | 0.1213 | 0.0527 – 0.1873 | 0.13 | computed vs source_reported |
| run_001_subagent_20261129T105945Z | AntiFold | 0.1751 | 0.1039 – 0.2351 | 0.18 | computed vs source_reported |

Bootstrap CI: 1000 resamples with seed 20261129. The common matched population
across all three models is 943 candidates, so the common-population ρ equals the
per-model eligible-population ρ shown above. Source values are the two-decimal
annotations printed in AbBiBench manuscript v3 Figure 3a for this assay.

### Interpretation

All three independently computed rankings are positively correlated with held-out
log enrichment, with modest effect sizes. AntiFold has the highest point estimate
in this panel (0.1751, CI 0.1039–0.2351); the three confidence intervals overlap,
so the point-estimate ordering is not a demonstrated superiority claim. The
computed values are close in magnitude to, but are not exact reproductions of, the
published assay-specific annotations. They were obtained with locally executed
pinned scorers and this downloaded dataset revision, not by copying published
numbers.

Direct-Kd fivefold Precision@k is not applicable to this enrichment assay and is
not reported. The 5A12 VEGF assay remains a separate scope and contributes nothing
to this comparison. Ranking correlations do not assign measured Kd to a sequence.

### Provenance and limitations

- Frozen scores and top-20 lists: `raw/frozen_scores_and_shortlists.json`
  (SHA-256 `5bde8e7ff2324caee590c7b5e358877df1b5838392020b3ecc42c8713d340b5d`),
  frozen at 2026-11-29T12:49:41Z before the single label join.
- Post-join evaluation: `raw/evaluation_full.json`; per-run tables in the result
  bundle `metrics.csv` and `benchmark_comparison.csv`.
- 4ZFG template H/L/A mapping validated with the constant two-residue CDR-H2
  panel-vs-template offset; 0 exclusions, 0 failed scores, 0 unmatched labels.
- MAIN disclosed limited prior label inspection during initial inventory; strict
  end-to-end blinding is not claimed. Freeze-before-join discipline was independently
  verified by the post-validation reviewer.
- See [comparison figure](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_019_abbibench_antibody_affinity_ranking/cross_run/figures/rho_comparison.png) for the numeric comparison with bootstrap CIs.

## Workflow outcomes

### run_001_proteinmpnn_esmif1_20261129_110247_80cea0

[Scientific report](../../../../results/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| model_id | rank | candidate_id | construct_class | score | frozen_utc |
|---|---|---|---|---|---|
| ProteinMPNN | 1 | 5a12_ang2_0291 | L_only | -1.2562765 | 2026-11-29T12:49:41.731776+00:00 |
| ProteinMPNN | 2 | 5a12_ang2_0342 | L_only | -1.2568959 | 2026-11-29T12:49:41.731776+00:00 |
| ProteinMPNN | 3 | 5a12_ang2_0290 | L_only | -1.2582095 | 2026-11-29T12:49:41.731776+00:00 |
| ProteinMPNN | 4 | 5a12_ang2_0292 | L_only | -1.2582713 | 2026-11-29T12:49:41.731776+00:00 |
| ProteinMPNN | 5 | 5a12_ang2_0848 | H_only | -1.2585752 | 2026-11-29T12:49:41.731776+00:00 |

[Complete shortlist](../../../../results/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_019_abbibench_antibody_affinity_ranking/cross_run/figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 3 rows</summary>

Records: `run_001_proteinmpnn_esmif1_20261129_110247_80cea0`.

[benchmark_comparison.csv](../../../../results/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/benchmark_comparison.csv). Byte-identical copies are displayed once.

| model_id | assay | endpoint | source_reported_value | computed_value | computed_ci95_low | computed_ci95_high | computed_n | source_basis | computed_basis | comparability | precision_at_k |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ProteinMPNN | 5a12_ang2 | Spearman rho | 0.13 | 0.10247675682935661 | 0.035457866908622626 | 0.17031057430878915 | 943 | AbBiBench manuscript v3 Figure 3a (two-decimal printed value) | computed from frozen scores vs source log enrichment | conditionally comparable; assay-specific but populations/method implementation may differ | not applicable (no direct-Kd labels) |
| ESM-IF1 | 5a12_ang2 | Spearman rho | 0.13 | 0.12126006156893922 | 0.05267621340798563 | 0.1872690732734723 | 943 | AbBiBench manuscript v3 Figure 3a (two-decimal printed value) | computed from frozen scores vs source log enrichment | conditionally comparable; assay-specific but populations/method implementation may differ | not applicable (no direct-Kd labels) |
| AntiFold | 5a12_ang2 | Spearman rho | 0.18 | 0.1751255399712206 | 0.10388824208158606 | 0.23512182106183407 | 943 | AbBiBench manuscript v3 Figure 3a (two-decimal printed value) | computed from frozen scores vs source log enrichment | conditionally comparable; assay-specific but populations/method implementation may differ | not applicable (no direct-Kd labels) |

</details>

[Evaluation guide](../../README.md).
