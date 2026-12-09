# Evaluation report — TASK-018 / run_002_iggm_20261128_052016_87d8b1

- **Task ID:** `TASK-018` (`task_018_iggm_paired_cdr_sequence_structure_codesign`)
- **Run ID:** `run_002_iggm_20261128_052016_87d8b1`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | bookkeeping question: ledger closed legitimately 'without repeating any science' |
| `workflow_planning` | 1 | Correct | 9.0 | byte-frozen artifacts, supported replace-stage path, review postdating validation |
| `workflow_execution` | 1 | Successful | 8.0 | ledger 13/13, deliverables byte-identical, controller verified_complete, session closed |
| `outcome` | 1 | Accepted | 8.0 | closure complete, science untouched; retained limitations disclosed |

## Run context

**Record 2**  Linked specialist chat for record 1 · specialist.
**Verified session**  `task18_subagent` · `20261128_052016_87d8b1`.
**Chat-to-result support**  Yes · record 1.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** bookkeeping question: ledger closed legitimately 'without repeating any science'

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-018-iggm-paired-cdr-sequence-structure-codesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-018/reference.md), [workflow record](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The Nov 28 session was asked to run task_018 end to end through `antibody-specialist-v2` with parallel workflows and to benchmark against the task's benchmark folder; two later campaign continuations asked whether the ledger gaps left by a scheduler-admission block could be closed legitimately without repeating any science.

The scientific hypothesis was record 1's: IgGM co-design of the six SNS-101 loops from the masked framework and antigen-only 8TBQ VISTA, in a plain arm and a framework-prior arm, with a frozen ranking rule and the paper's SAb-2023H2-Ab row as the published comparator. The continuations changed the question from science to bookkeeping: whether ten already-generated models, two scoring stages and one packaging stage could be registered in an authoritative ledger with executed controls and a post-validation review that the native controller would accept.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** byte-frozen artifacts, supported replace-stage path, review postdating validation

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-018/run_002_iggm_20261128_052016_87d8b1.json), [workflow record](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/workflow.md), [input manifest](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/input_manifest.json), [run code (`inline_native_recipes/message_65004_call_0_recipe_0.py`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/code/inline_native_recipes/message_65004_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Research first, then a parallel two-branch generation driver, scoring, packaging and review; on continuation, a `replace-stage` recovery, a versioned `_ledger_v3` rebuild, a fresh review chain and a controller re-pin.

The hierarchy for research was `antibody-specialist-v2` (`sa-0-d94a3c2f`) → `monoclonal-research-coordinator` (`sa-0-57f8f72d`) → five workers with 64 findings. The generation driver `code/run_generations.sh` ran the ten seeds under the shared GPU lock with warm task-root checkpoints. The first review chain was `sa-0-56022557` → `sa-0-7241892d` → `monoclonal-evidence-reviewer-v2` `sa-0-9f581cad`. The recovery plan kept the scientific artifacts byte-frozen, used the supported `replace-stage` path for the blocked stages, pointed `task_root` at the authoritative ledger root, and dispatched a new review `sa-0-50d77ad1` → `sa-0-fd42ab49` → `sa-0-245c0147` whose `started_at` postdates validation.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** ledger 13/13, deliverables byte-identical, controller verified_complete, session closed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/logs/execution_summary.md), [run code (`inline_native_recipes/message_65004_call_0_recipe_0.py`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/code/inline_native_recipes/message_65004_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Generation finished at 06:11:20Z with nine of ten seeds on the first pass and the tenth after a chunk_size 16 retry; the first review's findings were fixed; two continuations built the authoritative ledger and re-pinned the controller; the session closed at 07:03 after about 1.7 hours.

The review-driven fixes were adding the three executed controls (native identity, scrambled-CDR negative with seed 20261128, matched-input byte checks with candidate FASTA hashes), and correcting the drift, retry and endpoint-disclosure text in `report.md` and `run.json`. The first continuation reported the authoritative ledger at 13/13 stages, 5 returns, 64 findings, `check-complete complete=true` with plan `140ae8f2…` and results `6644c3d9…`, all seven canonical deliverables byte-identical to ledger-validated copies, and published `AUTHORITATIVE_LEDGER.md` because the byte-frozen deliverables still described earlier reconciliation attempts. The second continuation verified `controller.closure()` (`complete=true`), backed up the controller config, re-pointed `task_root`, confirmed a read-only tick returned `verified_complete`, and recorded `CLOSURE_RECONCILIATION.md`; the live tick then self-disabled the controller. The original report's bookkeeping section names the `_ledger_v2` reconciliation ledger (plan `159b562d…`, results `33a16ee6…`) and the matched-reference finding points at `_ledger_v3`.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** closure complete, science untouched; retained limitations disclosed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-018/comparisons/specialist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Recovery left the science untouched: 0 of 10 candidates passed E6, none was promoted, and the 8TBQ computed values remain separately scoped from the paper aggregates; 16 saved-specialist delegation records were consumed across research, two reviews and the recovery.

Ledger closure and controller closure both returned complete, with the 10 models, 170 metric rows and controls untouched. The archive view (505 message rows, status `partial` / `cli_close`) names run_001_specialist_20261130 as its related scientific run and states that it claims no new candidate generation or benchmark win. The older MONOCLONAL_SUBAGENT `run_002` on case 8FSJ was used only as code precedent and no 8FSJ result is counted. Retained limitations: held-out status unverified, IgGM emits no O atoms so E2 uses N/CA/C, E3/E5/E6 are reduced descriptors, no pH-selective binding claim.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-018-iggm-paired-cdr-sequence-structure-codesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-018/reference.md)
- [Run configuration](../../../config/tasks/TASK-018/run_002_iggm_20261128_052016_87d8b1.json)
- [Workflow record](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/workflow.md)
- [Input manifest](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_65004_call_0_recipe_0.py`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/code/inline_native_recipes/message_65004_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66470_call_0_recipe_0.py`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/code/inline_native_recipes/message_66470_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66496_call_0_recipe_0.py`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/code/inline_native_recipes/message_66496_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66502_call_0_recipe_0.py`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/code/inline_native_recipes/message_66502_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66510_call_0_recipe_0.py`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/code/inline_native_recipes/message_66510_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66537_call_0_recipe_0.py`)](../../../runs/TASK-018/run_002_iggm_20261128_052016_87d8b1/code/inline_native_recipes/message_66537_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-018/comparisons/specialist_vs_reference.md)
