# Evaluation report — TASK-002 / run_008_antibmpnn_protenix_20261119_163919_22a739

- **Task ID:** `TASK-002` (`task_002_pdl1_epitope_targeted_scfv_design`)
- **Run ID:** `run_008_antibmpnn_protenix_20261119_163919_22a739`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | two testable questions; parent control carried |
| `workflow_planning` | 1 | Correct | 8.5 | three lanes, submit-once policy, original hashes preserved |
| `workflow_execution` | 1 | Successful | 7.5 | W2 blocked per contract; W3 twelve predictions complete |
| `outcome` | 1 | Accepted | 6.5 | engagement agreed; ranking discordance unresolved, not averaged |

## Run context

**Record 8**  Partial specialist workflow · specialist.
**Verified session**  `task2_1_subagent` · `20261119_163919_22a739`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** two testable questions; parent control carried

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-002/reference.md), [workflow record](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

A second structure predictor was expected to confirm the AntiBMPNN shortlist's epitope engagement and whether the platform epitope_abgen route could be recovered.

The run tested two questions on the PD-L1 scFv task: whether Protenix, as a predictor independent of Boltz2, would reproduce the epitope engagement of the W1 AntiBMPNN shortlist (five candidates covering hotspots A37, A39, A41, A96, A98 under Boltz2), and whether the epitope-conditioned epitope_abgen platform route could be executed where the earlier normal-agent attempts (docs 6af8443c, 6af35ed3) had hung. The parent framework was positioned from the W1 cand_038 Boltz2 pose with H5 coordinates excluded from generation, and the un-redesigned parent control was carried for the cross-predictor ranking comparison.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** three lanes, submit-once policy, original hashes preserved

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739.json), [workflow record](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/workflow.md), [input manifest](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/input_manifest.json), [run code (`evaluation/analyze_screening.py`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/code/evaluation/analyze_screening.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow had three lanes: a verified W1 AntiBMPNN plus Boltz2 lane, a platform epitope_abgen lane, and a local Protenix second-predictor lane under a frozen assignment.

The saved state showed W1 complete (local AntiBMPNN plus Boltz2, 75 candidates to 5 eligible), W2 pinned to zero submissions and W3 never run. The plan was to execute W2 through the epitope_abgen module contract (epitope-conditioned, paired H/L, all-CDR masking) with a submit-once policy, and to run W3 with the local protenix-v2 checkpoint (symlinked into Protenix_fresh_official, no download) in two constructs: the intact scFv and a matched split-chain construct comparable to W1. The hierarchy was the saved antibody-specialist with the monoclonal-antibody-design coordinator, and the bundle (metrics.json, report.md section 6, benchmark_comparison.csv, cross_predictor_shortlist.csv) was to be updated with W1 content preserved and original FASTA/shortlist hashes unchanged.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** W2 blocked per contract; W3 twelve predictions complete

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/logs/execution_summary.md), [run code (`evaluation/analyze_screening.py`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/code/evaluation/analyze_screening.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

W3 completed all 12 Protenix predictions after one repaired launch, while W2 was accepted then blocked on a No Output Found result-service response.

W2 uploaded both positioned PDBs with sha256-matched receipts and submitted once: job epitope_abgen, doc_id 6aff4f14ed8fe7fa991f8ad9, experiment 20261119-193338Z-93caa8. The first boltzmann_status returned No Output Found with status unknown and safe_to_retry false; polling ended per contract, no resubmission was made, and a recheck about 37 minutes later returned the identical blocker, recorded in w2_platform/submission_receipt.json. W3 had one failed launch (a heredoc-JSON write lost when its wrapper command was rejected) that was repaired and rerun with GPU peak 3.8 GB of 24 GB; all 12 predictions returned rc 0 across the intact-scFv and matched split-chain constructs. The bundle was updated with metrics.json (287f290d), report.md section 6 (d80a5f9d), benchmark_comparison.csv and a new cross_predictor_shortlist.csv (481c8472).

## 4. Outcome — Accepted (`classification: 1`, `regression: 6.5/10`)

**Score justification:** engagement agreed; ranking discordance unresolved, not averaged

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Epitope engagement agreed across predictors (5/5 shortlist candidates cover all five hotspots) but ranking disagreed, with Protenix scoring the parent above every redesigned candidate.

Under the matched construct all five W1 shortlist candidates covered 5/5 hotspots in Protenix, agreeing with Boltz2 on engagement. Ranking disagreed: Protenix gave the un-redesigned parent control ipTM 0.78 above every redesigned candidate (0.39 to 0.72), whereas Boltz2 had ranked candidates 0.70 to 0.89; the discordance was escalated as unresolved and not averaged. Protenix per-candidate values included cand_002 ipTM 0.335 and cand_034 ipTM 0.3563 in the intact-scFv construct. A construct-sensitivity artifact (single-chain scFv versus split VH/VL flipping engagement) was recorded. W2 remained accepted-but-outcome-unknown on doc_id 6aff4f14ed8fe7fa991f8ad9, blocked on the platform result service, so the platform route contributed no candidates.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-002/reference.md)
- [Run configuration](../../../config/tasks/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739.json)
- [Workflow record](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/workflow.md)
- [Input manifest](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/logs/execution_summary.md)
- [Run code (`evaluation/analyze_screening.py`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/code/evaluation/analyze_screening.py)
- [Run code (`evaluation/prepare_boltz2_inputs.py`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/code/evaluation/prepare_boltz2_inputs.py)
- [Run code (`evaluation/run_boltz2_screening.py`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/code/evaluation/run_boltz2_screening.py)
- [Run code (`generation/prep_fixed_pos.py`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/code/generation/prep_fixed_pos.py)
- [Run code (`inline_native_recipes/message_28952_call_0_recipe_0.py`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/code/inline_native_recipes/message_28952_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_28994_call_0_recipe_0.py`)](../../../runs/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/code/inline_native_recipes/message_28994_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/specialist_vs_reference.md)
