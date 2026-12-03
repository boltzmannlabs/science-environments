# Task 20: Antibody specialist vs reference — flab antibody developability ranking

[Published reference and metric definitions](../../../definitions/TASK-020/reference.md).

[Antibody specialist vs reference](specialist_vs_reference.md)

## Best verified specialist results

G6.31 expression, 4,275 pairs: ProGen2-Small favorable-positive Pearson/Spearman/Kendall 0.31804/0.38634/0.26376; ESM2 arm 0.46469/0.44202/0.30031.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_progen2_esm2_20261129_110256_917dfe | specialist | completed | scientific record | [config](../../../../config/tasks/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe.json) · [results](../../../../results/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

## Calculated comparison: VEGF / G6.31 expression ranking

Run: `run_001_subagent_20261129T105945Z`. Comparator: published FLAb Koenig G6 Exp. ProGen2-Small row (reference.md; pinned corr CSV). All values below are favorable-positive convention, i.e. the negative of raw signed corr(mean perplexity, fitness); raw signed values remain in metrics.csv.

| Model / metric | Pearson r | Spearman rho | Kendall tau-b | Scope |
|---|---:|---:|---:|---|
| Published ProGen2-Small | 0.56160 | 0.44928 | 0.30745 | paper reference |
| Our ProGen2-Small (G1) | 0.31804 | 0.38634 | 0.26376 | 4,275 matched rows, zero-shot |
| Our ESM-2 150M (G2) | 0.46469 | 0.44202 | 0.30031 | 4,275 matched rows; no published Koenig G6 row |

Point estimates only: the frozen evaluator emitted signed correlations, p-values and matched-row counts (metrics.csv); no bootstrap intervals were produced in this run. The published reference has no uncertainty estimate.

Interpretation: the G1 reproduction is a genuine negative relative to the published ProGen2-Small Pearson (0.318 vs 0.562); rank agreement is closer (0.386 vs 0.449; tau 0.264 vs 0.307). Deviations: public HF checkpoint and transformers runtime adaptation; chain treatment and perplexity equation were matched to the pinned source. G2 is independent evidence for the panel, not a published-benchmark win. Expression enrichment only; no binding/yield claim.

![Results comparison](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_020_flab_antibody_developability_ranking/cross_run/figures/results_comparison.png)

Figure: favorable-positive correlations for the published ProGen2-Small reference and the two zero-shot arms. Bars are point estimates; no uncertainty intervals were produced in this run.

![Workflow results](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_020_flab_antibody_developability_ranking/cross_run/figures/workflow_results.png)

Figure: frozen scoring workflow — label-free paired sequences → G1/G2 shards → ranking freeze → single evaluator-only label join → signed metrics and comparison.

## Workflow outcomes

### run_001_progen2_esm2_20261129_110256_917dfe

[Scientific report](../../../../results/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| method | rank | row_id | source_row | mean_ppl | heavy | light | label_access |
|---|---|---|---|---|---|---|---|
| G1_progen2_small | 1 | row_00519 | 519 | 2.7637522477399457 | EVQLVESGGGLVQPGGSLRLSCAASGFTFSDYWIHWVRQAPGKGLEWVAGITPAGGYTYYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCARFVFFLPYAMDYWGQGTLVTVSS | DIQMTQSPSSLSASVGDRVTITCRASQDVSTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSYTTPPTFGQGTKVEIKR | evaluator_only |
| G1_progen2_small | 2 | row_01063 | 1063 | 2.764047340681947 | EVQLVESGGGLVQPGGSLRLSCAASGFTISDYWIHWVRQAPGKGLEWVAGITPAGGTTYYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCARFVFFLPYAMDYWGQGTLVTVSS | DIQMTQSPSSLSASVGDRVTITCRASQDVSTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSYTTPPTFGQGTKVEIKR | evaluator_only |
| G1_progen2_small | 3 | row_01062 | 1062 | 2.774840484438819 | EVQLVESGGGLVQPGGSLRLSCAASGFTISDYWIHWVRQAPGKGLEWVAGITPAGGSTYYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCARFVFFLPYAMDYWGQGTLVTVSS | DIQMTQSPSSLSASVGDRVTITCRASQDVSTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSYTTPPTFGQGTKVEIKR | evaluator_only |
| G1_progen2_small | 4 | row_03242 | 3242 | 2.776606985099474 | EVQLVESGGGLVQPGGSLRLSCAASGFTISDYWIHWVRQAPGKGLEWVAGITPAGGYTYYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCARFVFFLPYAMDYWGQGTLVTVSS | DIQMTQSPSSLSASVGDRVTITCRASQDVSTAVAWYQQKPGKAPKLLIYSASNLYSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSYTTPPTFGQGTKVEIKR | evaluator_only |
| G1_progen2_small | 5 | row_03247 | 3247 | 2.776790697923012 | EVQLVESGGGLVQPGGSLRLSCAASGFTISDYWIHWVRQAPGKGLEWVAGITPAGGYTYYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCARFVFFLPYAMDYWGQGTLVTVSS | DIQMTQSPSSLSASVGDRVTITCRASQDVSTAVAWYQQKPGKAPKLLIYSASTLYSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSYTTPPTFGQGTKVEIKR | evaluator_only |

[Complete shortlist](../../../../results/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_020_flab_antibody_developability_ranking/cross_run/figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 12 rows</summary>

Records: `run_001_progen2_esm2_20261129_110256_917dfe`.

[benchmark_comparison.csv](../../../../results/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/benchmark_comparison.csv). Byte-identical copies are displayed once.

| scope | task_id | dataset | model | metric | value | source | orientation |
|---|---|---|---|---|---|---|---|
| published_reference | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | ProGen2-Small | pearson_r | 0.5616031881352544 | FLAb supp tables 2/4/6 via benchmark reference.md and pinned corr CSV | published positive expression-favorable sign |
| newly_calculated | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | G1_progen2_small | pearson_r | 0.3180361462300075 | MAIN calculator on frozen predictions and evaluator-only labels | sign-inverted raw correlation (-raw) to published favorable-positive convention |
| newly_calculated_raw | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | G1_progen2_small | pearson_r | -0.3180361462300075 | MAIN calculator | raw signed corr(mean_ppl, fitness), lower ppl expected better |
| published_reference | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | ProGen2-Small | spearman_rho | 0.44928031569009264 | FLAb supp tables 2/4/6 via benchmark reference.md and pinned corr CSV | published positive expression-favorable sign |
| newly_calculated | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | G1_progen2_small | spearman_rho | 0.3863376026690142 | MAIN calculator on frozen predictions and evaluator-only labels | sign-inverted raw correlation (-raw) to published favorable-positive convention |
| newly_calculated_raw | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | G1_progen2_small | spearman_rho | -0.3863376026690142 | MAIN calculator | raw signed corr(mean_ppl, fitness), lower ppl expected better |
| published_reference | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | ProGen2-Small | kendall_tau_b | 0.30744769422800594 | FLAb supp tables 2/4/6 via benchmark reference.md and pinned corr CSV | published positive expression-favorable sign |
| newly_calculated | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | G1_progen2_small | kendall_tau_b | 0.2637635125231996 | MAIN calculator on frozen predictions and evaluator-only labels | sign-inverted raw correlation (-raw) to published favorable-positive convention |
| newly_calculated_raw | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | G1_progen2_small | kendall_tau_b | -0.2637635125231996 | MAIN calculator | raw signed corr(mean_ppl, fitness), lower ppl expected better |
| newly_calculated_no_published_reference | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | G2_esm2_150m | pearson_r | 0.4646938400185276 | MAIN calculator | sign-inverted to favorable-positive convention; no published Koenig G6 row for this model |
| newly_calculated_no_published_reference | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | G2_esm2_150m | spearman_rho | 0.44201811761428306 | MAIN calculator | sign-inverted to favorable-positive convention; no published Koenig G6 row for this model |
| newly_calculated_no_published_reference | task_020_flab_antibody_developability_ranking | Koenig G6 Exp. | G2_esm2_150m | kendall_tau_b | 0.3003069091074265 | MAIN calculator | sign-inverted to favorable-positive convention; no published Koenig G6 row for this model |

</details>

[Evaluation guide](../../README.md).
