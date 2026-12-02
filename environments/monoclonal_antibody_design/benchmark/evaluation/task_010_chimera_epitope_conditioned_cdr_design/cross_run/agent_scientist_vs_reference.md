# Task 10: Agent Scientist vs reference — chimera epitope conditioned cdr design

Task **10** · 1 Agent Scientist and 1 specialist scientific records · 2 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_010_chimera_epitope_conditioned_cdr_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_trop2_chimera | Agent Scientist | completed | scientific record | [run](../../../../runs/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/run.json) · [config](../../../../config/tasks/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera.json) · [results](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## task_010_chimera_epitope_conditioned_cdr_design — workflow comparison


### Workflow Results

The local RAAD 292-complex evaluation and the TROP-2 five-candidate panel answer different questions. The former evaluates generated H3 loops in native framework context; the latter evaluates independently predicted unrelaxed three-chain complexes for one target. Neither is an exact published-protocol reproduction.

| RAAD benchmark metric | Local mean ± population SD | Paper RAAD mean ± SD | Scope |
|---|---:|---:|---|
| H3 AAR | 0.368 ± 0.131 | 0.38 ± 0.13 | Descriptive; protocol/candidate budget not fully matched |
| H3 Cα RMSD (Å) | 1.976 ± 0.829 | 1.95 ± 0.87 | Descriptive; both H3 self-aligned |
| TM | 0.200 ± 0.119 | 0.21 ± 0.13 | Descriptive; implementation equivalence unverified |
| Native-target PPL from saved generation logits | 9.045 ± 4.294 | 3.31 ± 0.47 | Context and paper implementation equivalence not established |
| CAAR | 0.195 ± 0.230 | 0.21 ± 0.23 | Different native contact masks; not directly comparable |
| H3-only Cα DockQ-like proxy | 0.645 ± 0.220 | 0.64 ± 0.21 | Scope/implementation unverified; neither labeled canonical DockQ here |

### TROP-2 shortlist

Five generator-ranked unique sequences were structurally modeled; all recovered **0/20** native H3–antigen 8 Å Cα contact pairs. Rank 4 epitope F1 = 0.25 uses antigen-residue overlap, a different metric. Scores are single-target values, not estimates of the test-set mean. The subset was declared after rank-2 reference evaluation; 65 other unique sequences were not structurally evaluated. Structures are unrelaxed; MolProbity measurements are not pass/fail and do not establish affinity.

### Saved results

[Report](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/scientific_report.md) · [Candidate inventory](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/candidates.csv) · [Candidate metrics](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/metrics.csv) · [Shortlist](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/shortlist.csv) · Sequences (original locator unavailable in this checkout: `../../Results/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/sequences.fasta`) · [Benchmark CSV](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/benchmark_comparison.csv).

### Results figures

![RAAD benchmark values and reported variation](figures/benchmark_raad_comparison.png)

Published vs local RAAD means and standard deviations. Numerical proximity is descriptive, not proof of a matched reproduction.

![TROP-2 shortlist candidate metrics](figures/results_comparison.png)

One independently predicted unrelaxed complex per generator rank; metric definitions and scale are shown in each panel.

![TROP-2 workflow and findings](figures/workflow_results.png)

Workflow scope, model count, selection limitation and recovered-contact result.

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 12 rows</summary>


Records: `run_001_trop2_chimera`.


[benchmark_comparison.csv](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_reference_RAAD_H3 | published_scope | executed_value | executed_scope |
|---|---|---|---|---|
| aar | 0.38±0.13 | CHIMERA-Bench leaderboard, epitope_group/H3, official run (mean±std) | 0.3685 | this work, epitope_group/H3, 292 test complexes, mean |
| caar | 0.21±0.23 | paper 4.5 Å native heavy-atom paratope; benchmark aggregation | 0.1950 | this work 8 Å C-alpha native H3 contacts; not the paper-described CAAR mask |
| ppl | 3.31±0.47 | paper-defined native-token PPL; source implementation equivalence unverified | 3.3691 | generated-argmax-token PPL, not native-target PPL; not directly comparable |
| rmsd | 1.95±0.87 | CHIMERA-Bench leaderboard, epitope_group/H3, official run (mean±std) | 1.9761 | this work, epitope_group/H3, 292 test complexes, mean |
| tm_score | 0.21±0.13 | CHIMERA-Bench leaderboard, epitope_group/H3, official run (mean±std) | 0.1998 | this work, epitope_group/H3, 292 test complexes, mean |
| fnat | 0.49±0.30 | CHIMERA-Bench leaderboard, epitope_group/H3, official run (mean±std) | 0.5265 | this work, epitope_group/H3, 292 test complexes, mean |
| irmsd | 1.64±0.86 | CHIMERA-Bench leaderboard, epitope_group/H3, official run (mean±std) | 1.6593 | this work, epitope_group/H3, 292 test complexes, mean |
| dockq_ca_proxy | 0.64±0.21 | paper CA-based DockQ-like score; exact evaluation scope and K unverified | 0.6451 | this work H3 CA 8 Å fixed-native-context proxy; not canonical DockQ |
| epitope_f1 | 0.67±0.27 | CHIMERA-Bench leaderboard, epitope_group/H3, official run (mean±std) | 0.6689 | this work, epitope_group/H3, 292 test complexes, mean |
| n_liabilities | 0.71±0.62 | CHIMERA-Bench leaderboard, epitope_group/H3, official run (mean±std) | 0.4349 | this work, epitope_group/H3, 292 test complexes, mean |
| chimera_s | 0.48±0.11 | CHIMERA-Bench leaderboard, epitope_group/H3, official run (mean±std) | 0.4763 | this work, epitope_group/H3, 292 test complexes, mean |
| chimera_b | 0.48±0.20 | CHIMERA-Bench leaderboard, epitope_group/H3, official run (mean±std) | 0.4924 | this work, epitope_group/H3, 292 test complexes, mean |


</details>


[Evaluation guide](../../README.md).
