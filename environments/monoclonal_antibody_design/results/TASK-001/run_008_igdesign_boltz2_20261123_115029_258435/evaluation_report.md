# Evaluation report — TASK-001 / run_008_igdesign_boltz2_20261123_115029_258435

- **Task ID:** `TASK-001` (`task_001_her2_trastuzumab_interaction_optimization`)
- **Run ID:** `run_008_igdesign_boltz2_20261123_115029_258435`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | inverse folding gain over reference in matched trimer lane |
| `workflow_planning` | 1 | Correct | 9.5 | nine frozen stages, PASS gate, independent review required |
| `workflow_execution` | 1 | Successful | 8.5 | 817-row session, receipts retained, pruned envelopes repaired authentically |
| `outcome` | 1 | Accepted | 8.0 | gate-passers reported; below-reference ipTM disclosed |

## Run context

**Record 8**  Linked chat for records 2 and 3 · specialist.
**Verified session**  `task1_subagent` · `20261123_115029_258435`.
**Chat-to-result support**  Yes · record 3.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** inverse folding gain over reference in matched trimer lane

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md), [benchmark definition](../../../benchmark/definitions/TASK-001/reference.md), [workflow record](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Language-model inverse folding on the fixed 1N8Z complex was expected to outperform per-chain AntiBMPNN on CDR compatibility with the crystal paratope–epitope geometry.

The specialist's hypothesis was that language-model inverse folding (IgDesign: ESM-2 3B + igMPNN) on the fixed 1N8Z crystal complex, with the light chain and HER2 both present as condition, would recover CDR sequences more compatible with the crystal paratope–epitope geometry than the normal agent's per-chain AntiBMPNN run, and that this would show up as a Prodigy and ipTM gain over the predicted trastuzumab reference inside one matched trimer lane.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.5/10`)

**Score justification:** nine frozen stages, PASS gate, independent review required

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435.json), [workflow record](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/workflow.md), [input manifest](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/input_manifest.json), [run code (`inline_native_recipes/message_40000_call_0_recipe_0.py`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/code/inline_native_recipes/message_40000_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Nine frozen stages with a pre-declared selection rule, a PASS gate and reference-first lane qualification.

The same nine-stage plan as record 3 (plan `2d53c9e9…`), with the frozen pre-evaluation selection rule, the frozen PASS gate, the reference through every stage in the same batch, and independent review required before publication. The hierarchy was `antibody-specialist-v2` → `monoclonal-research-coordinator` → five approved workers (19 delegation records in this session).

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** 817-row session, receipts retained, pruned envelopes repaired authentically

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/logs/execution_summary.md), [run code (`inline_native_recipes/message_40000_call_0_recipe_0.py`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/code/inline_native_recipes/message_40000_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Eight Boltz2 trimers plus reference, retention scoring, and a Nov 25 repair of three pruned research-receipt envelopes.

Archived session (817 message rows): the research hierarchy returned three genuine leaf receipts (antigen, benchmark, scout), the EV-0 GPU-launch approval block and its resolution, the reference-first lane qualification (recall_A 1.000), the candidate trimers, scoring, retention gate and bundle, and the result review that produced the D-008 ipTM erratum. On Nov 25 the three consumed `delegate_task` envelopes were found to have been pruned as spillover files, so fresh authentic returns were taken through the hierarchy under the provenance boundary (no state.db edits, no reconstructed returns); both closure gates then passed. The archive folder also retains the earlier fresh-campaign results the session compared against: a 16-candidate Boltz2/Prodigy panel (`fresh_results_report.md`, best T001-A-001 at −11.5 vs reference −10.4) and the run_001 recovery package with its `comparison.md` and reviewer `findings.md`.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** gate-passers reported; below-reference ipTM disclosed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Seven of eight IgDesign candidates passed the frozen gate; best mean dG −9.30 versus reference −8.55; this archive shares the result files of records 2 and 3.

Matched-trimer result: T001-D-008 led the frozen rank key at mean Prodigy dG −9.30 (Δ −0.75 vs reference) but with pair ipTM 0.480 below the reference 0.541; D-001 gave the best combined profile (−9.10 dG, pair ipTM 0.702); D-004 was the only clash-free candidate; D-003 was excluded on four clashes. The archive's own additional material — the 16-candidate fresh-campaign Boltz2/Prodigy panel (`fresh_results_report.md`, best T001-A-001 at −11.5 vs reference −10.4) and the run_001 recovery package with `comparison.md` and reviewer `findings.md` — is retained as context and is not a second result.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-001/reference.md)
- [Run configuration](../../../config/tasks/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435.json)
- [Workflow record](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/workflow.md)
- [Input manifest](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_40000_call_0_recipe_0.py`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/code/inline_native_recipes/message_40000_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_40021_call_0_recipe_0.py`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/code/inline_native_recipes/message_40021_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42407_call_0_recipe_0.py`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/code/inline_native_recipes/message_42407_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42417_call_0_recipe_0.py`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/code/inline_native_recipes/message_42417_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42423_call_0_recipe_0.py`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/code/inline_native_recipes/message_42423_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42425_call_0_recipe_0.py`)](../../../runs/TASK-001/run_008_igdesign_boltz2_20261123_115029_258435/code/inline_native_recipes/message_42425_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/specialist_vs_reference.md)
