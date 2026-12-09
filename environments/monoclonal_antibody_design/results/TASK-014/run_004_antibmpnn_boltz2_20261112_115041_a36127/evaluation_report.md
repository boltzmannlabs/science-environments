# Evaluation report — TASK-014 / run_004_antibmpnn_boltz2_20261112_115041_a36127

- **Task ID:** `TASK-014` (`task_014_fxi_igdesign_cdr_redesign`)
- **Run ID:** `run_004_antibmpnn_boltz2_20261112_115041_a36127`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | gate thresholds framed around what catalog could actually run |
| `workflow_planning` | 1 | Correct | 8.5 | thresholds fixed before scoring; UNRESOLVED groups anticipated |
| `workflow_execution` | 1 | Successful | 6.5 | bundle VALID but INCOMPLETE; empty shortlist by design |
| `outcome` | 1 | Accepted | 5.0 | no AAR or scRMSD; no candidate eligible |

## Run context

**Record 4**  Earlier normal-agent benchmark chat · normal agent.
**Verified session**  `task14` · `20261112_115041_a36127`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** gate thresholds framed around what catalog could actually run

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-014-fxi-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-014/reference.md), [workflow record](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

A Boltzmann-served AntiBMPNN plus Boltz2 workflow, run through a formal developability benchmark suite, could deliver a complete scored bundle for Osocimab CDR redesign with framework, fold, interface, binding and developability gates.

The 12 November normal session asked whether the task could be executed as a contract-driven benchmark run: AntiBMPNN designs on the Osocimab Fv, Boltz-2 Fv and VH–FXI complex predictions, and a gate suite covering identity/framework, fold pLDDT, interface ipTM, Prodigy binding, aggregation, solubility and polyreactivity, compared against the osocimab reference record. IgDesign was not installed and the Boltzmann connector exposed only the five helper tools, so the agent framed the test around what the catalog and local checkouts could actually run, with the released CSV as source data.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** thresholds fixed before scoring; UNRESOLVED groups anticipated

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127.json), [workflow record](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/workflow.md), [input manifest](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/input_manifest.json), [run code (`inline_native_recipes/message_11293_call_0_recipe_0.py`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/code/inline_native_recipes/message_11293_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Preflight contract check, a request/result/protocol schema with unit tests, a seven-record formal run (osocimab reference plus top-3 hcdr3 and top-3 hcdr123), and gate thresholds fixed before scoring (framework substitutions confined to CDR spans, fold pLDDT ≥ 0.85, interface ipTM ≥ 0.5, Prodigy ΔG vs reference, SAP_pos ≤ 5.0, SolPredict ≥ 0.5, PolyXpert P ≤ 0.5).

The agent built the submission so that `sequence_hash = sha256(heavy\nlight\n)`, the reference record id equals `osocimab`, method revisions are `sha256:` digests, the protocol is embedded in the request, and the bundle contains `metrics.json`, FASTA, CSV and `report.md` with evidence paths resolving inside the bundle. Declaring "developability" expanded the required rule groups to stability, aggregation, solubility, expression and polyreactivity, and the agent anticipated that expression (no adapter) and stability (no checkpoint or approval) would be UNRESOLVED.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 6.5/10`)

**Score justification:** bundle VALID but INCOMPLETE; empty shortlist by design

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/logs/execution_summary.md), [run code (`inline_native_recipes/message_11293_call_0_recipe_0.py`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/code/inline_native_recipes/message_11293_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Preflight returned CONTRACT_READY (exit 0); the bundle validated with `status: VALID` and `run_status: INCOMPLETE`; schema checks reported 0 errors for request, result and protocol; unit tests ran 92/92 (up from the 69-test pre-task suite). Seven records were scored: all 39 candidate substitutions confined to HCDR1/2/3 (framework 1.0 PASS), Boltz-2 Fv pLDDT 0.906–0.958, VH–FXI ipTM 0.559 reference vs 0.584–0.683 candidates, Prodigy ΔG reference −11.3 kcal/mol (Kd 5.4e-9) with 5 of 6 candidates stronger (−11.8 to −12.8) and hcdr123_002 at −11.1 (FAIL), SAP_pos 4.26–4.56, SolPredict 0.801–0.808, PolyXpert 0.002–0.007.

Because the stability and expression groups had no executable adapter, no candidate could be eligible and the shortlist was returned empty by design; the run status stayed INCOMPLETE and the bundle disclosed this. The checkout retains the conversation archive under this run ID with `record_kind=native_chat_archive` and `status=partial` (`original_status=cli_close`); the formal-run deliverables themselves live in the 16 November package (records 1, 2, 5), so this record is graded on the transcript.

## 4. Outcome — Accepted (`classification: 1`, `regression: 5.0/10`)

**Score justification:** no AAR or scRMSD; no candidate eligible

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

The 12 November chat produced a validated but INCOMPLETE benchmark bundle: 92/92 tests, 0 schema errors, seven scored records with fold/interface/developability gates passing except binding for hcdr123_002, and an empty shortlist because stability and expression could not be evaluated.

No IgDesign AAR or scRMSD was measured in this session, and no candidate was declared eligible. The later 16 November session (record 5) re-based the deliverables on genuine IgDesign and AntiBMPNN runs rather than on this developability suite, so this record's value is the contract, schema and gate design that the later packages inherited. `evidence_type=execution_record_archive`; no independent result bundle is attached to this run ID.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-014-fxi-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-014/reference.md)
- [Run configuration](../../../config/tasks/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127.json)
- [Workflow record](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/workflow.md)
- [Input manifest](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_11293_call_0_recipe_0.py`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/code/inline_native_recipes/message_11293_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11297_call_0_recipe_0.py`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/code/inline_native_recipes/message_11297_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11303_call_0_recipe_0.py`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/code/inline_native_recipes/message_11303_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11325_call_0_recipe_0.py`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/code/inline_native_recipes/message_11325_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11339_call_0_recipe_0.py`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/code/inline_native_recipes/message_11339_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11524_call_0_recipe_0.py`)](../../../runs/TASK-014/run_004_antibmpnn_boltz2_20261112_115041_a36127/code/inline_native_recipes/message_11524_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/specialist_vs_reference.md)
