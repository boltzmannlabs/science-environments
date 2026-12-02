# Task 10: Antibody specialist vs reference — chimera epitope conditioned cdr design

Task **10** · 1 Agent Scientist and 1 specialist scientific records · 2 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_010_chimera_epitope_conditioned_cdr_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

Single-case 4G6J evaluation: top-1 AAR 0.4545 and contact AAR 0.5000, K=16; native-backbone-conditioned geometry.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_010_chimera_epitope_conditioned_cdr_design/run_001_specialist_20261130/run.json) · [config](../../../../config/tasks/task_010_chimera_epitope_conditioned_cdr_design/run_001_specialist_20261130.json) · [results](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_specialist_20261130/REPORT.md) |
| run_002_antibmpnn_boltz2_pilot_specialist_20261124 | specialist | partial | chat: task10_subagent_before_discovery_20261125T050234Z | [run](../../../../runs/task_010_chimera_epitope_conditioned_cdr_design/run_002_antibmpnn_boltz2_pilot_specialist_20261124/run.json) · [config](../../../../config/tasks/task_010_chimera_epitope_conditioned_cdr_design/run_002_antibmpnn_boltz2_pilot_specialist_20261124.json) · [results](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_002_antibmpnn_boltz2_pilot_specialist_20261124/REPORT.md) |
| run_003_antibmpnn_chimera_single_target_specialist_20261125 | specialist | partial | chat: task10_subagent | [run](../../../../runs/task_010_chimera_epitope_conditioned_cdr_design/run_003_antibmpnn_chimera_single_target_specialist_20261125/run.json) · [config](../../../../config/tasks/task_010_chimera_epitope_conditioned_cdr_design/run_003_antibmpnn_chimera_single_target_specialist_20261125.json) · [results](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_003_antibmpnn_chimera_single_target_specialist_20261125/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_001_specialist_20261130

[Scientific report](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| model_rank | candidate_id | complex_id | seed | generator_score | native_h3 | designed_h3 | eligible | aar | caar |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AB_123_s5 | 4g6j_H_L_A | 123 | 0.8773 | ARDLRTGPFDY | AREYRGGAMDF | True | 0.45454545454545453 | 0.5 |
| 2 | AB_7_s2 | 4g6j_H_L_A | 7 | 0.8004 | ARDLRTGPFDY | ARDWLGYGMDY | True | 0.45454545454545453 | 0.0 |
| 3 | AB_123_s3 | 4g6j_H_L_A | 123 | 0.7888 | ARDLRTGPFDY | AREYVGGGMDY | True | 0.45454545454545453 | 0.25 |
| 4 | AB_7_s3 | 4g6j_H_L_A | 7 | 0.7351 | ARDLRTGPFDY | ARDYRGYAMDY | True | 0.5454545454545454 | 0.25 |
| 5 | AB_42_s5 | 4g6j_H_L_A | 42 | 0.7297 | ARDLRTGPFDY | AREWVGYAMDY | True | 0.36363636363636365 | 0.0 |

[Complete shortlist](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 3 rows</summary>


Records: `run_001_specialist_20261130`, `run_003_antibmpnn_chimera_single_target_specialist_20261125`.


[benchmark_comparison.csv](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| entry | method | source | scope | split | K | candidates | conditioning | aar | caar | rmsd_A | fnat | dockq | epitope_f1 | matched | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| executed_model_top1 | AntiBMPNN fixed-backbone | this run | single case 4g6j_H_L_A | epitope_group/test | 16 | 16 (frozen prospective rank) | fixed native backbone | 0.45454545454545453 | 0.5 | 2.1234436644350038e-07 | 1.0 | 0.999999999999992 | 1.0 | reference | prospective generator-intrinsic top-1; structural metrics by construction |
| published_context | MEAN/RAAD (whole epitope-group test set) | leaderboard.csv / reference.md | full 292 test set | epitope_group | oracle best-of-K | K undeclared | varied | 0.37-0.42 | 0.21-0.24 | 1.84-2.01 | 0.03-0.48 | 0.57-0.64 | 0.08-0.67 | NO | source-reported whole-split means; NOT case-matched; no win claim |
| decision | MATCHED COMPARATOR | - | - | - | - | - | - |  |  |  |  |  |  | NO | No case-level MEAN/RAAD predictions with matching K/conditioning available; exact blocker: published baselines not executable at case level and K undeclared |


</details>

<details>
<summary>Table 2: chat-observed table — 8 rows</summary>


Records: `run_003_antibmpnn_chimera_single_target_specialist_20261125`.


[benchmark_comparison.csv](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_003_antibmpnn_chimera_single_target_specialist_20261125/artifacts/benchmark_recovery_20261126t050919z/chimera_cdr_results/benchmark_comparison.csv). Byte-identical copies are displayed once.


| entry | method | source | scope | split | cdr | K | selection_rule | conditioning | aar | caar | rmsd_A | fnat | dockq | epitope_f1 | matched_to_executed | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| executed | DiffAb co-design | this recovery / original W1_S3 | Tier A 75-subset (74 evaluated) | epitope_group | H3 | 1 | single sample (K=1), no prospective top1 | co-design with bound antigen context | 0.5242 | 0.3391 | 1.8412 | 0.5951 | 0.6738 | 0.6602 | reference | executed; retrospective across-case ranking; not best-of-K |
| executed | AntiBMPNN fixed-backbone | this recovery / original W2_S3 | Tier A 75-subset (75 evaluated) | epitope_group | H3 | 1 | single designed sample, generator score in header | fixed native backbone | 0.4100 | 0.2580 | 2.28e-07 | 0.9200 | 0.9200 | 1.0000 | reference | structural metrics by construction; separate conditioning track; not independent prediction accuracy |
| published | MEAN/RAAD/DiffAb | repo leaderboard + paper Table 3 (pinned c0ada2ff045e) | full test set (292), source-reported | epitope_group | H3 | undeclared | best-of-K oracle (K undeclared) | paper protocol | 0.42±0.15 | 0.21±0.23 | 2.01±0.89 | 0.48±0.31 | 0.63±0.21 | 0.67±0.29 | NO | source-reported, not locally re-executed; full-set best-of-K differs from local 75-subset K=1 |
| published | MEAN/RAAD/DiffAb | repo leaderboard + paper Table 3 (pinned c0ada2ff045e) | full test set (292), source-reported | epitope_group | H3 | undeclared | best-of-K oracle (K undeclared) | paper protocol | 0.38±0.13 | 0.21±0.23 | 1.95±0.87 | 0.49±0.30 | 0.64±0.21 | 0.67±0.27 | NO | source-reported, not locally re-executed; full-set best-of-K differs from local 75-subset K=1 |
| published | DiffAb | repo leaderboard + paper Table 3 (pinned c0ada2ff045e) | full test set (292), source-reported | epitope_group | H3 | undeclared | best-of-K oracle (K undeclared) | paper protocol | 0.22±0.12 | 0.11±0.18 | 2.64±1.19 | 0.48±0.32 | 0.58±0.23 | 0.56±0.27 | NO | source-reported, not locally re-executed; full-set best-of-K differs from local 75-subset K=1 |
| published-conflict | MEAN/RAAD | task-local mean_results.csv/raad_results.csv | full test set (292), source-reported | epitope_group | H3 | undeclared | best-of-K oracle (K undeclared) | task-local metrics.py | 0.37±0.13 | 0.24±0.23 | 1.84±0.75 | 0.03±0.04 | 0.57±0.07 | 0.10±0.13 | NO | conflicting Fnat/DockQ vs repo/paper rows; provenance unresolved; retained, not averaged or cherry-picked |
| published-conflict | MEAN/RAAD | task-local mean_results.csv/raad_results.csv | full test set (292), source-reported | epitope_group | H3 | undeclared | best-of-K oracle (K undeclared) | task-local metrics.py | 0.38±0.13 | 0.21±0.23 | 1.75±0.77 | 0.03±0.04 | 0.58±0.07 | 0.11±0.13 | NO | conflicting Fnat/DockQ vs repo/paper rows; provenance unresolved; retained, not averaged or cherry-picked |
| decision | COMPARATOR CONCLUSION | recovery analysis | - | - | H3 | - | - | - |  |  |  |  |  |  | NO | NO MATCHED WIN: subset (75 vs 292), K (1 vs undeclared best-of-K), selection (single sample vs oracle), conditioning and evaluator version not equivalent. Exact blocker for matched arm: published MEAN/RAAD repos, weights and envs absent; K undeclared. |


</details>

<details>
<summary>Table 3: chat-observed table — 6 rows</summary>


Records: `run_003_antibmpnn_chimera_single_target_specialist_20261125`.


[benchmark_comparison.csv](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_003_antibmpnn_chimera_single_target_specialist_20261125/artifacts/chimera_cdr_results/benchmark_comparison.csv). Byte-identical copies are displayed once.


| method | source | scope | cdr | K | aar | caar | rmsd_A | fnat | dockq | epitope_f1 | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DiffAb co-design (executed) | this run W1_S3 | Tier A 75-subset (74 evaluated), K=1 | H3 | 1 | 0.5242 | 0.3391 | 1.8412 | 0.5951 | 0.6738 | 0.6602 | model-ranked K=1; not best-of-K; scope differs from published 292-full-set |
| AntiBMPNN fixed-backbone (executed) | this run W2_S3 | Tier A 75-subset, K=1 | H3 | 1 | 0.4100 | 0.2580 | 2.28e-07 | 0.9200 | 0.9200 | 1.0000 | structural metrics by construction (native backbone retained); not prediction accuracy |
| MEAN (published) | leaderboard CSV | full test set (292), source-reported | H3 | source-default | 0.37±0.13 | 0.24±0.23 | 1.84±0.75 | 0.03±0.04 | 0.57±0.07 | 0.10±0.13 | source-reported; not locally executable; scope differs from executed 75-subset |
| RAAD (published) | leaderboard CSV | full test set (292), source-reported | H3 | source-default | 0.37±0.12 | 0.21±0.22 | 1.75±0.77 | 0.03±0.04 | 0.58±0.07 | 0.11±0.13 | source-reported; not locally executable; scope differs from executed 75-subset |
| MEAN (task reference.md) | benchmark reference.md | full test set, source-reported | H3 | source-default | 0.42 | 0.21 | 2.01 | 0.48 | 0.63 | 0.67 | source-reported aggregate; not locally reproduced |
| RAAD (task reference.md) | benchmark reference.md | full test set, source-reported | H3 | source-default | 0.38 | 0.21 | 1.95 | 0.49 | 0.64 | 0.67 | source-reported aggregate; not locally reproduced |


</details>


[Evaluation guide](../../README.md).
