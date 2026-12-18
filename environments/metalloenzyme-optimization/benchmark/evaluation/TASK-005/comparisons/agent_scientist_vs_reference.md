# Task 5: Agent Scientist vs reference — Binuclear copper tyrosinase thermostability

[Benchmark definition](../../../definitions/TASK-005.md) · [Reference data](../../../reference_data/TASK-005/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_tyrosinase_ddg_20261208` | Agent Scientist (`metalloenzyme-optimization`, Boltzmann/ThermoMPNN saturation screen on 2ZWD homology model) | `completed` (single-substitution screen; 20 eligible candidates; no decisive winner) | `Rejected` decisive winner — N244G/N244C best eligible (−0.919 / −0.806 kcal/mol); no variant clears the 0.1 kcal/mol replicate-noise band decisively; no multi-mutant combinations constructed | [report](../../../../results/TASK-005/run_001_tyrosinase_ddg_20261208/REPORT.md) · [evaluation](../../../../results/TASK-005/run_001_tyrosinase_ddg_20261208/evaluation.json) · [metrics](../../../../results/TASK-005/run_001_tyrosinase_ddg_20261208/metrics.json) · [run](../../../../runs/TASK-005/run_001_tyrosinase_ddg_20261208/run.json) |

## Quantitative comparison against benchmark criteria

| Benchmark criterion | Required / Reference | Observed | Outcome |
| --- | --- | --- | --- |
| Canonical WT identity (nucleotide → proteins) | `MF288894.1` (1,353 bp) → `ATX68182.1` (276 aa) / `ATX68183.1` (136 aa), translations verified | Verified; hashes in `parent_inputs.json` | **Pass** |
| Parent model & matched conditions | identical preparation, metal state, ΔΔG definition | 2ZWD renumbered; 3 replicates (rep1 original + 2 jittered, 0.3 Å); apo convention; matched across all variants | **Pass** |
| Screening coverage (single substitutions) | saturation screen at editable positions | 5,460 rows/replicate = 273 positions × 20 subs; full 5,187 variant rows (273 × 19 × 3 reps) | **Pass** |
| Eligibility gate (Cu-ligand / pocket / MelC1 interface) | no Cu-ligand, no pocket, no MelC1-interface mutations | 20 eligible; 10 template-context no-ops excluded; 13 MelC1-interface candidates excluded (E50*, R114*, T137G) | **Pass (with exclusions recorded)** |
| Definitive winner beyond replicate noise | improvement beyond replicate noise | N244G −0.919 kcal/mol SD 0.004; N244C −0.806 SD 0.048; all other eligible |ΔΔG| < 0.4 | **Marginal (only N244G/N244C, no decisive clearance)** |
| Multi-mutant combinations | rebuilt and independently evaluated | **0 constructed** (task requires this; not reached) | **Not reached** |

## Evaluation summary

From [`evaluation.json`](../../../../results/TASK-005/run_001_tyrosinase_ddg_20261208/evaluation.json) (`evaluation_status: "completed"`): eligible shortlist = 20; no-op excluded = 10; multi-mutant combinations = 0; outcome = `Rejected` decisive winner (no variant clears the replicate-noise threshold decisively).

## Four-stage evaluation summary

From `evaluation.json` (`evaluation_status: "completed"`): outcome = no variant clears the replicate-noise threshold decisively; best eligible N244G (−0.919 kcal/mol mean), N244C (−0.806 kcal/mol).
