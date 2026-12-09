# Evaluation report — TASK-023 / run_001_thermompnn_freesasa_20261129_110321_08ccd5

- **Task ID:** `TASK-023` (`task_023_abagym_antibody_interface_mutation_scoring`)
- **Run ID:** `run_001_thermompnn_freesasa_20261129_110321_08ccd5`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.5 | three pre-registered scores, directions fixed, cetuximab-only evaluation defined |
| `workflow_planning` | 1 | Correct | 9.5 | preregistration.json fixed population, thresholds, ties; numbering verified 659/659 |
| `workflow_execution` | 1 | Successful | 9.0 | seven stages first attempt; frozen before label join; doc fix |
| `outcome` | 1 | Accepted | 9.0 | negative AUC retained; orientation sensitivity flagged not_used_for_method_selection |

## Run context

**Record 1**  Completed specialist mutation-score analysis · specialist.
**Verified session**  `task23_subagent` · `20261129_110321_08ccd5`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.5/10`)

**Score justification:** three pre-registered scores, directions fixed, cetuximab-only evaluation defined

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-023-abagym-antibody-interface-mutation-scoring/task.md), [benchmark definition](../../../benchmark/definitions/TASK-023/reference.md), [workflow record](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Would a per-substitution stability ΔΔG from ThermoMPNN, an in-complex solvent-accessibility baseline, or their equal-weight rank aggregate order the 659 cetuximab interface mutations by the EGFR DMS score?

The specialist asked whether three pre-registered scores computed on the AbAgym-prepared cetuximab–EGFR complex (`Cetuximab_1yy9.pdb`, chains H/L antibody, A antigen) would rank the 659 antibody H/L substitutions of `EGFR_2013_Cetuximab` in agreement with the source DMS measurement: WF1 ThermoMPNN ens1 stability ΔΔG (higher = more disruptive), WF2 relative solvent accessibility of the WT residue in complex (buried = more disruptive, score −RSA), and WF3 a 0.5/0.5 mean of within-method percentile ranks. The benchmark reference's Table 1 averages (FoldX5.1 ρ 0.25 / AUC 0.72, RSA baseline ρ 0.28 / AUC 0.69, seven other predictors) are mixed-target means, so the task-matched test was a cetuximab-only Spearman ρ and a top-5%-disruptive ROC-AUC computed within this one DMS experiment.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.5/10`)

**Score justification:** preregistration.json fixed population, thresholds, ties; numbering verified 659/659

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5.json), [workflow record](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/workflow.md), [input manifest](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/input_manifest.json), [run code (`original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map.py`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/code/original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Ruled out the binding-specific platform tool for explicit substitutions, pre-registered three local workflows with frozen score directions, and fixed the population, numbering map and evaluation rule before any label column was read.

Boltzmann `stability-binding-ddg` was inspected first: it accepts residue positions or ranges rather than explicit substitutions and requires a two-chain complex, so it cannot score 659 specific H/L mutations; FoldX 5.1 was present but its license had expired on 2025-12-31. ThermoMPNN ens1 (local `ThermoMPNN-ens1.ckpt` with ProteinMPNN `v_48_020.pt`) and FreeSASA were selected as executable open-source fallbacks, and no Boltzmann job was submitted. `preregistration.json` fixed the population (`DMS_name == EGFR_2013_Cetuximab`, chain in {H, L}, 659 rows and 659 unique `mut_name`s from `AbAgym_data_full_interface.csv`, sha256 `41685353…`; the metadata's 608 figure kept as a discrepancy), the three score directions, and an evaluation plan with Spearman ρ against raw `DMS_score` and ROC-AUC on the top 5% by lowest DMS (threshold = 5th percentile, positives = ceil(0.05 × 659) = 33, ties by ascending `mut_name`, 2,000 bootstrap resamples at seed 20261129). ANARCI Kabat numbering mapped every mutation to the parent residue (659/659 verified, 0 unmapped), with five CDR-H3 labels (H100–H105) resolved by WT-residue identity at the exact PDB index and recorded as corrections. The hierarchy `antibody-specialist-v2 → monoclonal-research-coordinator → five approved workers` returned research records only; the antigen researcher retrieved the AbAgym README orientation statement before the label join.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** seven stages first attempt; frozen before label join; doc fix

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/logs/execution_summary.md), [run code (`original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map.py`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/code/original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Ran ThermoMPNN saturation over the 1,044-residue complex and FreeSASA over 8,019 heavy atoms, froze all three score files with hashes at 12:04:34Z, and evaluated after a separate label join.

Seven stages completed on the first attempt: `S0_prep`, `S1_prereg`, `S2_wf1`, `S3_wf2`, `S4_wf3`, `S5_eval`, `S6_package`. The WF1 log shows the ProteinMPNN `v_48_020.pt` weights loading, dropout set to 0.0, and single-mutant predictions for the 1,044-residue protein generated in 0.68 s, with `n_scored` 659 and `n_failed` 0 (`WF1_thermompnn_scores.json`, sha256 `86765cc0…`). WF2 FreeSASA produced 659 RSA scores (`6928bb3d…`) and WF3 the aggregate (`2613c917…`). `frozen_scores.json` (sha256 `3d4ac120…`) and its sha256 manifest were written at 2026-11-29T12:04:34Z with the barrier note that no label column had been read; only then were `DMS_score`, `MinMax_normalized_DMS_score` and `Rank_quartile_normalized_DMS_score` joined into `raw/evaluation_labels_isolated.csv`, and `S5_eval` computed Spearman, ROC-AUC and bootstrap intervals. The session took five specialist delegations between 11:03 and 13:04 UTC. A post-validation reviewer finding (evidence-reviewer-final.13) corrected the documented alternative-orientation rule: the positive class is the 33 highest-DMS variants selected by rank, not a literal `>=` 95th-percentile cutoff, which has 72 tied variants; AUC values were unchanged. The result package was then assembled with seven required deliverables, the isolated label table, the three raw score files and a sha256 manifest.

## 4. Outcome — Accepted (`classification: 1`, `regression: 9.0/10`)

**Score justification:** negative AUC retained; orientation sensitivity flagged not_used_for_method_selection

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-023/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Within-EGFR Spearman was 0.1920 (ThermoMPNN), 0.3184 (RSA) and 0.3585 (aggregate); top-5%-disruptive AUC was 0.4413, 0.5228 and 0.4464, and a source-implied orientation flipped AUC to 0.5315 / 0.6519 / 0.6257 without changing ρ.

On 659 evaluated variants (33 positives / 626 negatives) WF1 ThermoMPNN gave ρ 0.191996 (95% CI 0.1129 to 0.2657, p = 6.8e-7) and AUC 0.441282 (0.3228 to 0.5511); WF2 RSA gave ρ 0.318381 (0.2470 to 0.3867, p = 5.4e-17) and AUC 0.522824; WF3 aggregate gave ρ 0.358510 (0.2867 to 0.4239, p = 2.0e-21) and AUC 0.446365. The AUC below 0.5 for the two stability-based scores was retained as a negative result rather than reoriented. `orientation_sensitivity.json` records the AbAgym README statement that positive DMS scores are escape mutations and recomputes AUC with highest-DMS as disruptive on the same frozen scores (WF1 0.531513, WF2 0.651878, WF3 0.625690), flagged `not_used_for_method_selection`. The paper's mixed-target means are listed as `source_reported_aggregate` and not a cetuximab baseline; a differing benchmark copy (sha256 `59987578…`) is retained as a provenance discrepancy while `f2532e66…` is the pin used for metric definitions. `matched_reference_finding.json` carries `matched_reference_numeric_gain: false` and `confirmed_paper_equivalent_benchmark_win: false`; `base_vs_specialist.json` lists `base_runs: []`, status `no_packaged_base_agent_run` and `controlled_harness_superiority_established: false`. A 20-variant shortlist of binding-retaining variants was selected from frozen WF1 ΔΔG before labels were examined.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-023-abagym-antibody-interface-mutation-scoring/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-023/reference.md)
- [Run configuration](../../../config/tasks/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5.json)
- [Workflow record](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/workflow.md)
- [Input manifest](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/logs/execution_summary.md)
- [Run code (`original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map.py`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/code/original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map.py)
- [Run code (`original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map_anarci.py`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/code/original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map_anarci.py)
- [Run code (`original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map_v2.py`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/code/original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map_v2.py)
- [Run code (`original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map_v3.py`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/code/original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/build_numbering_map_v3.py)
- [Run code (`original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/evaluate.py`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/code/original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/evaluate.py)
- [Run code (`original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/freeze_scores.py`)](../../../runs/TASK-023/run_001_thermompnn_freesasa_20261129_110321_08ccd5/code/original/src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129t105945z/code/freeze_scores.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-023/comparisons/specialist_vs_reference.md)
