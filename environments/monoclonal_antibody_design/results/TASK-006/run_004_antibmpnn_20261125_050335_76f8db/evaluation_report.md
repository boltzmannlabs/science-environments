# Evaluation report — TASK-006 / run_004_antibmpnn_20261125_050335_76f8db

- **Task ID:** `TASK-006` (`task_006_vhh_ha_rsv_fixed_framework_design`)
- **Run ID:** `run_004_antibmpnn_20261125_050335_76f8db`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | beat parent humanness without losing energy; 3EAK control |
| `workflow_planning` | 1 | Correct | 8.5 | timestamped predeclared rule; five validated stages; review |
| `workflow_execution` | 1 | Successful | 8.0 | rebuild, parser fix, 37/37 passed; two review chains closed |
| `outcome` | 1 | Accepted | 7.5 | 37-candidate bundle evidenced; RSV specificity negative, honestly scoped |

## Run context

**Record 3**  Evaluation and closure of the VHH panel: structural rebuild, PRODIGY parser repair, OASis/Aggrescan3D/BioPhi scoring, shortlist, and two review cycles with ledger repair · specialist.
**Verified session**  `task6_subagent` · `20261125_050335_76f8db`.
**Chat-to-result support**  Yes · record 1.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** beat parent humanness without losing energy; 3EAK control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-006-vhh-ha-rsv-fixed-framework-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-006/reference.md), [workflow record](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The Nov 24 sequences, once scored under matched conditions against the 3EAK parent, would show whether CDR-only AntiBMPNN designs beat the parent on humanness without losing interface energy or specificity.

The session resumed from the Nov 24 checkpoint with the hypothesis that the already-generated panel could be evaluated under the predeclared selection rule without any regeneration. It treated the unmodified 3EAK scaffold as the matched control for every descriptor and required the HA and RSV campaigns to be scored separately. Specificity was defined as the PRODIGY dG difference between the on-target antigen and the decoy, with the expectation that a specific design keeps on-target dG more negative than decoy dG.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** timestamped predeclared rule; five validated stages; review

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-006/run_004_antibmpnn_20261125_050335_76f8db.json), [workflow record](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/workflow.md), [input manifest](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/input_manifest.json), [run code (`inline_native_recipes/message_53017_call_0_recipe_0.py`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/code/inline_native_recipes/message_53017_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Reused generation; planned structural rebuild by threading, PRODIGY on 53 complex pairs, OASis humanness, Aggrescan3D 2.0 aggregation, BioPhi specificity, a predeclared mean-rank shortlist, then a five-stage validated ledger with independent review.

The session reused the Nov 24 PPIFlow and AntiBMPNN sequences and planned no new sampling. The evaluation pipeline threaded each designed CDR onto the fixed scaffold, ran PRODIGY on every candidate-antigen and candidate-decoy pair (53 complex pairs), OASis against the 23 GB reference database, Aggrescan3D 2.0 on all 37 candidates, and BioPhi for the on-target/decoy split. Selection followed the rule predeclared at 2026-11-25T07:25Z: mean rank across humanness, aggregation, interface energy and specificity, per campaign. Closure required five validated stages (S_candidate, S_property, S_specificity, S_interface, S_bundle), disposal of all findings and an independent evidence review through the saved hierarchy.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** rebuild, parser fix, 37/37 passed; two review chains closed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/logs/execution_summary.md), [run code (`inline_native_recipes/message_53017_call_0_recipe_0.py`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/code/inline_native_recipes/message_53017_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Threading was invalid and rebuilt; PRODIGY first pass gave 106 scores (98 ok, 8 no_contacts), the parser was fixed and the final set was 108 (100 ok, 8 no_contacts); Aggrescan3D 2.0 failed on backbone-only inputs then passed 37/37; 58 findings were disposed; review sa-0-ea07211d accepted with notes; a second fresh review sa-0-04c409f2 closed the ledger after repair.

The first threading output could not be used, so the VHH structure was rebuilt by re-threading the designed CDRs onto the fixed scaffold. PRODIGY ran on 53 complex pairs and returned 106 scores, of which 8 were flagged no_contacts; a parser fix removed the format error and the rerun produced 108 scores with 100 ok and 8 genuine no-contact results retained. OASis Identity was computed for all 37 candidates. Aggrescan3D 2.0 initially failed on all 37 backbone-only inputs and passed 37/37 after the structure fix. BioPhi supplied specificity. The shortlist took the top 5 per campaign under the predeclared rule. The ledger was repaired with native_run_id attribution so each stage pointed at the real native run; 58 findings were disposed; the first review chain (entry sa-0-01e7dabf, coordinator sa-0-b3311c3b, leaf sa-0-ea07211d) returned accept_with_notes, and a second chain (entry sa-0-04020734, coordinator sa-0-128b9216, leaf sa-0-04c409f2) disposed the evrev3 findings and the controller recorded closure.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** 37-candidate bundle evidenced; RSV specificity negative, honestly scoped

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

The scored bundle holds 37 candidates with OASis Identity 0.6134 to 0.7143 for the best design, PRODIGY on-target dG unchanged or weaker than the parent, and a 10-row shortlist; no controlled base-versus-specialist comparison or published win was recorded.

OASis Identity for antibmpnn_10 reached 0.7143 against the 0.6134 parent (matched_reference_numeric_gain true on that descriptor only). PRODIGY on-target dG for the HA shortlist ranged from -18.9 (antibmpnn_11) to -16.0 (antibmpnn_12) against a -17.1 parent, and for RSV from -15.7 (antibmpnn_14) to -14.8 (antibmpnn_02) against -15.9, so no RSV design improved on-target energy. Specificity deltas for the HA shortlist were 0.8 to 3.7 kcal/mol and for RSV -1.4 to 0.0 kcal/mol, meaning RSV designs bound the decoy as well as or better than the target. base_vs_specialist.json records status no_packaged_base_agent_run with controlled_harness_superiority_established false; matched_reference_finding.json sets confirmed_paper_equivalent_benchmark_win false. Experimental binding was not measured and the OASis gain is a sequence descriptor.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-006-vhh-ha-rsv-fixed-framework-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-006/reference.md)
- [Run configuration](../../../config/tasks/TASK-006/run_004_antibmpnn_20261125_050335_76f8db.json)
- [Workflow record](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/workflow.md)
- [Input manifest](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_53017_call_0_recipe_0.py`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/code/inline_native_recipes/message_53017_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53028_call_0_recipe_0.py`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/code/inline_native_recipes/message_53028_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53057_call_0_recipe_0.py`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/code/inline_native_recipes/message_53057_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53220_call_0_recipe_0.py`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/code/inline_native_recipes/message_53220_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53224_call_0_recipe_0.py`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/code/inline_native_recipes/message_53224_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53241_call_0_recipe_0.py`)](../../../runs/TASK-006/run_004_antibmpnn_20261125_050335_76f8db/code/inline_native_recipes/message_53241_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-006/comparisons/specialist_vs_reference.md)
