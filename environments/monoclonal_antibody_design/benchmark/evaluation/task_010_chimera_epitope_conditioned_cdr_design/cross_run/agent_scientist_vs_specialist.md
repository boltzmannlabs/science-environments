# Task 10: Agent Scientist vs antibody specialist — chimera epitope conditioned cdr design

Task **10** · 1 Agent Scientist and 1 specialist scientific records · 2 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

[Published reference and metric definitions](../../../definitions/task_010_chimera_epitope_conditioned_cdr_design/reference.md).

## Specialist result highlight

Single-case 4G6J evaluation: top-1 AAR 0.4545 and contact AAR 0.5000, K=16; native-backbone-conditioned geometry.

## All scientific runs

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_010_chimera_epitope_conditioned_cdr_design/run_001_specialist_20261130/run.json) · [config](../../../../config/tasks/task_010_chimera_epitope_conditioned_cdr_design/run_001_specialist_20261130.json) · [results](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_specialist_20261130/REPORT.md) |
| run_001_trop2_chimera | Agent Scientist | completed | scientific record | [run](../../../../runs/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/run.json) · [config](../../../../config/tasks/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera.json) · [results](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_001_trop2_chimera/REPORT.md) |

## Linked chat evidence

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_002_antibmpnn_boltz2_pilot_specialist_20261124 | specialist | partial | chat: task10_subagent_before_discovery_20261125T050234Z | [run](../../../../runs/task_010_chimera_epitope_conditioned_cdr_design/run_002_antibmpnn_boltz2_pilot_specialist_20261124/run.json) · [config](../../../../config/tasks/task_010_chimera_epitope_conditioned_cdr_design/run_002_antibmpnn_boltz2_pilot_specialist_20261124.json) · [results](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_002_antibmpnn_boltz2_pilot_specialist_20261124/REPORT.md) |
| run_003_antibmpnn_chimera_single_target_specialist_20261125 | specialist | partial | chat: task10_subagent | [run](../../../../runs/task_010_chimera_epitope_conditioned_cdr_design/run_003_antibmpnn_chimera_single_target_specialist_20261125/run.json) · [config](../../../../config/tasks/task_010_chimera_epitope_conditioned_cdr_design/run_003_antibmpnn_chimera_single_target_specialist_20261125.json) · [results](../../../../results/task_010_chimera_epitope_conditioned_cdr_design/run_003_antibmpnn_chimera_single_target_specialist_20261125/REPORT.md) |

## How to read the comparison

Use the two reference reports above for candidate tables, score direction, matched controls and complete workflow coverage. Agent modes are shown side by side; their differing workflows, budgets and evaluators do not constitute a controlled delegation experiment.

## Detailed workflow comparison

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

[Evaluation guide](../../README.md).
