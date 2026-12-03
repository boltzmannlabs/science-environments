# Task 21: Antibody specialist vs reference — abdesign antibody binding retention

[Published reference and metric definitions](../../../definitions/TASK-021/reference.md).

[Antibody specialist vs reference](specialist_vs_reference.md)

## Best verified specialist results

PD-1 retention: 51 pembrolizumab and 43 sasanlimab mutants evaluated; parent-specific signed correlations are retained in the metric tables.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_gearbind_bindddg_20261129_110304_c1a82b | specialist | completed | scientific record | [config](../../../../config/tasks/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b.json) · [results](../../../../results/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

## Comparison — task_021_abdesign_antibody_binding_retention

Authoritative results: /home/boltzmann10/new_agent_scienece_env/monoclonal_antibody_design/task_021_abdesign_antibody_binding_retention/run_005_authoritative_20261129T164000Z/results/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z/
Run: run_001_subagent_20261129T105945Z. Scorer: GearBind BindDDG (cleaned_native_reference), 94/94 scored, WT excluded.

### Newly calculated, parent-specific (primary)
| Parent | n | Pearson r (95% CI) | Spearman rho (95% CI) |
|---|---:|---|---|
| 5GGS / pembrolizumab | 51 | 0.0117 (-0.3622, 0.3466) | -0.1129 (-0.3879, 0.1438) |
| 6XKR / sasanlimab | 43 | -0.1201 (-0.3191, 0.0970) | -0.1494 (-0.4345, 0.1388) |

Pooled secondary: Pearson r = -0.0060 (n=94), not a parent-specific result.
Bootstrap: 2,000 resamples, seed 21, scipy.stats 1.13.1.

### Published reference context (NOT parent-specific baselines)
The benchmark reference reports only cross-target discussion approximations: Spearman about 0.0–0.1 for DSMBind/Binding-DDG-predictor/RDE-PPI collectively, and FoldX Pearson about 0.3–0.5. These are not 5GGS or 6XKR coefficients and are not thresholds; they are shown only as context.

### Interpretation
Both parent-specific correlations are near zero or negative, consistent with the source paper's observation that binding-prediction models generalize poorly to the AbDesign panel. This is a valid negative result, retained without tuning. Preparation sensitivity is undefined (only one preparation completed), not zero.

![Per-parent correlations](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_021_abdesign_antibody_binding_retention/cross_run/figures/parent_correlations.png)

Figure: signed Pearson r and Spearman rho with 95% bootstrap intervals for each parent, computed on the frozen 94-mutant panel against same-plate parent-normalized ELISA retention; WT excluded.

## Workflow outcomes

### run_001_gearbind_bindddg_20261129_110304_c1a82b

[Scientific report](../../../../results/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| parent_pdb | rank | stable_id | oriented_score |
|---|---|---|---|
| 5GGS | 1 | T21-5GGS-0211 | 0.23103000000000004 |
| 5GGS | 2 | T21-5GGS-0214 | 0.12586333333333333 |
| 5GGS | 3 | T21-5GGS-0248 | 0.12321 |
| 5GGS | 4 | T21-5GGS-0243 | 0.11775000000000001 |
| 5GGS | 5 | T21-5GGS-0250 | 0.10637333333333332 |

[Complete shortlist](../../../../results/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_021_abdesign_antibody_binding_retention/cross_run/figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 8 rows</summary>

Records: `run_001_gearbind_bindddg_20261129_110304_c1a82b`.

[benchmark_comparison.csv](../../../../results/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/benchmark_comparison.csv). Byte-identical copies are displayed once.

| record_scope | method | metric | value | ci95_low | ci95_high | n | units | source_scope | note |
|---|---|---|---|---|---|---|---|---|---|
| source_reported_context | DSMBind/Binding-DDG-predictor/RDE-PPI collective | Spearman rho | ~0.0-0.1 |  |  |  | unitless | cross-target paper Discussion approximation | NOT a PD-1 parent-specific baseline; non-comparable context only |
| source_reported_context | FoldX | Pearson r | ~0.3-0.5 |  |  |  | unitless | cross-target paper Discussion approximation | NOT a PD-1 parent-specific baseline; non-comparable context only |
| newly_calculated | GearBind BindDDG (cleaned_native_reference) | Pearson r (5GGS) | 0.011709279387569833 | -0.3621771675306406 | 0.34659721235551444 | 51 | unitless | original AbDesign 5GGS mutants vs same-plate normalized ELISA retention | WT excluded; signed; seed 21 bootstrap 2000 |
| newly_calculated | GearBind BindDDG (cleaned_native_reference) | Spearman rho (5GGS) | -0.11285067873303167 | -0.3878776234887222 | 0.14377060518560145 | 51 | unitless | original AbDesign 5GGS mutants vs same-plate normalized ELISA retention | WT excluded; signed; seed 21 bootstrap 2000 |
| newly_calculated | GearBind BindDDG (cleaned_native_reference) | Pearson r (6XKR) | -0.1201356517437777 | -0.3191142490616704 | 0.09696735713506989 | 43 | unitless | original AbDesign 6XKR mutants vs same-plate normalized ELISA retention | WT excluded; signed; seed 21 bootstrap 2000 |
| newly_calculated | GearBind BindDDG (cleaned_native_reference) | Spearman rho (6XKR) | -0.14937320816798982 | -0.4345199069554322 | 0.13884109193736408 | 43 | unitless | original AbDesign 6XKR mutants vs same-plate normalized ELISA retention | WT excluded; signed; seed 21 bootstrap 2000 |
| newly_calculated_secondary | GearBind BindDDG | Pooled Pearson r | -0.006024187871443808 | -0.2768502833398188 | 0.2668513241126638 | 94 | unitless | pooled 5GGS+6XKR | secondary only; not a parent-specific result |
| newly_calculated | GearBind BindDDG | Preparation sensitivity delta r/rho |  |  |  | 0 | unitless | one preparation completed | Only one preparation completed; cross-preparation delta requires &gt;=2 completed preparations on a shared mutant intersection. Null, not zero. |

</details>

[Evaluation guide](../../README.md).
