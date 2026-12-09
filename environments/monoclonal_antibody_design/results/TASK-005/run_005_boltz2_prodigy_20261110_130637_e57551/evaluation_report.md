# Evaluation report — TASK-005 / run_005_boltz2_prodigy_20261110_130637_e57551

- **Task ID:** `TASK-005` (`task_005_gal3bp_glycan_aware_interface_refinement`)
- **Run ID:** `run_005_boltz2_prodigy_20261110_130637_e57551`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 7.0 | reference-anchored screen hypothesis; no numeric criteria |
| `workflow_planning` | 1 | Correct | 7.5 | cross-validation planned; E1 redefined after no-contact result |
| `workflow_execution` | 0 | Unsuccessful | 5.0 | chat ended mid-reconciliation; SASA 10x bug unreconciled |
| `outcome` | 0 | Rejected | 4.0 | no final report; SASA values unreliable, NEEDS_INPUT |

## Run context

**Record 5**  Earlier normal-agent audit · normal agent.
**Verified session**  `task5` · `20261110_130637_e57551`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 7.0/10`)

**Score justification:** reference-anchored screen hypothesis; no numeric criteria

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md), [benchmark definition](../../../benchmark/definitions/TASK-005/reference.md), [workflow record](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The original Boltzmann-tool task was attempted and asked whether the study's reference complex, BDBV-43 paired sequences and E1 mapping could be verified so a matched Mut1 comparison could be made.

The session (task5, 20261110_130637_e57551, 624 messages) was asked to design multiple Boltzmann workflows for Gal-3BP (LGALS3BP, Q08380) on the BDBV-43 scaffold, evaluate epitope E1, compare with Mut1 and account for glycosylation, reporting NEEDS_INPUT if the study's reference complex, paired sequences or epitope mapping could not be verified. It found a prior run that had used PDB 7KEW (chain G VH 112 aa, chain J VL 106 aa, CDR-H3 ARDEIIGADS, IGHV1-69) with full-length LGALS3BP (585 aa), no explicit glycans and a CANNOT COMPARE verdict. The working hypothesis was that a Boltz2 reference prediction plus AntiBMPNN redesign and a custom glycan-aware SASA could give a reference-anchored screen even without the study inputs.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 7.5/10`)

**Score justification:** cross-validation planned; E1 redefined after no-contact result

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551.json), [workflow record](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/workflow.md), [input manifest](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/input_manifest.json), [run code (`inline_native_recipes/message_7215_call_1_recipe_0.py`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/code/inline_native_recipes/message_7215_call_1_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

A Boltz2 reference prediction, AntiBMPNN CDR redesign, Prodigy interface scoring, a custom glycan occlusion model and open-source cross-validation against Prodigy and BiOTITE.

The plan covered workflow design and selection across Boltzmann tools, end-to-end execution of the selected AntiBMPNN-plus-Boltz2 route, benchmark comparison with the paper, validation with open-source tools (Prodigy 2.4.0 reproduction of the paper's dG and contact counts; BiOTITE SASA cross-validation), and documentation under results/README.md plus a detailed task report and evidence/workflow_design.md. E1 was redefined from the empty contact surface to the solvent-exposed BACK-domain surface (260-360) after the Boltz2 reference complex showed no physical interface (ipTM 0.323).

## 3. Workflow execution — Unsuccessful (`classification: 0`, `regression: 5.0/10`)

**Score justification:** chat ended mid-reconciliation; SASA 10x bug unreconciled

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/logs/execution_summary.md), [run code (`inline_native_recipes/message_7215_call_1_recipe_0.py`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/code/inline_native_recipes/message_7215_call_1_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Boltz2 gave the reference complex ipTM 0.323 with no BACK-domain contact, Prodigy parsing failed on a regex, the custom SASA was found 10x too high versus BiOTITE (285,172 versus 26,962.7 A2), and the chat ended mid-reconciliation.

The Boltz2 reference prediction returned ipTM 0.323 (BDBV-43 does not bind Gal-3BP), so 0 E1 residues were found in contact and the E1 definition was moved to the exposed BACK-domain surface. Prodigy output parsing failed on the regex for scientific notation (dG matched exactly once parsed; Kd derived). The custom probe-based SASA gave 285,172 A2 for the 4603-atom antigen versus BiOTITE's 26,962.7 A2 (about 10x); the chat traced it to an occlusion test using d < r_j instead of d < r_probe + r_j, but the corrected version gave 0.40x BiOTITE, and it was still reconciling radii conventions (Bondi versus ProtOr) in its last messages. A BACK-domain dSASA of 34.2 A2 already in metrics.json was flagged as computed with the buggy algorithm, with the earlier 1629.5 value deemed unreliable. The chat did not reach a final summary; the archive holds REPORT.md, provenance.json and artifacts.

## 4. Outcome — Rejected (`classification: 0`, `regression: 4.0/10`)

**Score justification:** no final report; SASA values unreliable, NEEDS_INPUT

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

No closed result was produced: the reference complex was low-confidence (ipTM 0.323), the glycan SASA numbers were unreliable, and the paper comparison stayed NEEDS_INPUT; chat-to-result support is partial.

No final report was written by this session. The usable observations were the Boltz2 reference ipTM 0.323, the Prodigy 2.4.0 reproduction of the paper's four dG and contact-count values, and the identification of the SASA occlusion bug that invalidated the custom absolute SASA values (285,172 versus BiOTITE 26,962.7 A2) and the BACK-domain dSASA of 34.2 A2. The study's reference complex, Mut1 sequence and E1 mapping were not obtained (NEEDS_INPUT). The archive REPORT.md states it is an archive view of existing work with no new candidate generation, benchmark win or controlled comparison. Not established: any validated glycan occlusion value from this session, any candidate evaluation, and any paper reproduction; the AntiBMPNN route itself was completed later in run_001.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-005/reference.md)
- [Run configuration](../../../config/tasks/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551.json)
- [Workflow record](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/workflow.md)
- [Input manifest](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_7215_call_1_recipe_0.py`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/code/inline_native_recipes/message_7215_call_1_recipe_0.py)
- [Run code (`inline_native_recipes/message_7315_call_0_recipe_0.py`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/code/inline_native_recipes/message_7315_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_7377_call_0_recipe_0.py`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/code/inline_native_recipes/message_7377_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_7381_call_0_recipe_0.py`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/code/inline_native_recipes/message_7381_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_7385_call_0_recipe_0.py`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/code/inline_native_recipes/message_7385_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_7406_call_0_recipe_0.py`)](../../../runs/TASK-005/run_005_boltz2_prodigy_20261110_130637_e57551/code/inline_native_recipes/message_7406_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/specialist_vs_reference.md)
