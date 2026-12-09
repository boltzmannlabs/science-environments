# Evaluation report — TASK-005 / run_006_antibmpnn_igdesign_20261114_110418_c0bdfc

- **Task ID:** `TASK-005` (`task_005_gal3bp_glycan_aware_interface_refinement`)
- **Run ID:** `run_006_antibmpnn_igdesign_20261114_110418_c0bdfc`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | lane B: move ipTM band above reference 0.32 |
| `workflow_planning` | 1 | Correct | 8.0 | two executed lanes, blocked lanes documented, deliverables enumerated |
| `workflow_execution` | 1 | Successful | 8.0 | 97 candidates; voided resubmit caught; C/D unexecuted as documented |
| `outcome` | 1 | Accepted | 7.5 | negative result corroborated by two engines; Mut1 NEEDS_INPUT |

## Run context

**Record 6**  Portfolio chat linked to normal routes · normal agent.
**Verified session**  `task5_1` · `20261114_110418_c0bdfc`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** lane B: move ipTM band above reference 0.32

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md), [benchmark definition](../../../benchmark/definitions/TASK-005/reference.md), [workflow record](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The portfolio chat asked which of four design lanes could be executed end to end for Gal-3BP and whether the executable IgDesign lane would beat the reference prediction where the completed AntiBMPNN lane had not.

The session (task5_1, 20261114_110418_c0bdfc, 897 messages) ran the task's multiple-workflow requirement under the monoclonal.md distinct-strategy rule. Lane A was the existing fixed-backbone AntiBMPNN both-chain CDR redesign (already executed as gal3bp_results, run_001); lane B was local IgDesign LMDesign codesign of heavy CDR1-3, antigen-conditioned, as a new end-to-end run; lane C was platform epitope_abgen backbone regeneration; lane D was local AgCDR-diff backbone regeneration. The hypothesis for lane B was that antigen-conditioned LM redesign would move the AFM ipTM band above the reference 0.32 where AntiBMPNN had reached 0.68 rank-1 but no persistent contacts.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** two executed lanes, blocked lanes documented, deliverables enumerated

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc.json), [workflow record](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/workflow.md), [input manifest](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/input_manifest.json), [run code (`inline_native_recipes/message_15933_call_2_recipe_0.py`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/code/inline_native_recipes/message_15933_call_2_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Two executed lanes and two documented unexecuted records, each with the monoclonal.md src and results trees, a Boltzmann Multimer matched evaluation and sequence-echo verification.

Lane B ran local IgDesign (checkpoints plus a validated wrapper existed) with 100 samples, CDR/framework/sequence gates, top-3 selection by CE loss, matched AF2-Multimer on Boltzmann (3 jobs), sequence-echo verification, Prodigy, interface chemistry, simplified glycan analysis and five-model persistence under the same definitions as run_001. Lane C was blocked by three independent 404-forever epitope_abgen jobs and lane D by a missing finetuned AgCDR-diff checkpoint and crashing repo comparison scripts, both recorded as unexecuted. Deliverables per lane: workflow.md, run.yaml, code, inputs, logs, report, metrics, candidates, FASTA, shortlist, structures, raw and benchmark_comparison.csv, plus task-level Results.md and RUN_INDEX.md.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 97 candidates; voided resubmit caught; C/D unexecuted as documented

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/logs/execution_summary.md), [run code (`inline_native_recipes/message_15933_call_2_recipe_0.py`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/code/inline_native_recipes/message_15933_call_2_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

IgDesign gave 97 unique candidates from 100 samples (3 rejected for new Cys), 3 Multimer jobs completed after one voided resubmit, and all three candidates scored ipTM 0.27 to 0.29 with 0 persistent pairs; lanes C and D stayed unexecuted.

IgDesign generated 100 samples, the gates retained 97 unique (3 rejected for new Cys, framework byte-identical, CDR-mask-only edits) and the top-3 by CE loss were G3I-01/02/03. Three Multimer jobs completed; one submission was voided pre-download because the antigen was corrupted in transcription (caught by diffing against the payload file) and a clean resubmit succeeded, logged in job_registry.json. Sequence echo was exact for VH, VL and antigen on all three. Across all 15 models ipTM was 0.27 to 0.29 (reference band 0.26 to 0.32), Prodigy -9.1/-8.4/-9.2 against reference -9.2 (best ties), 0 interface pairs persisting in at least 3/5 models, interface RMSD 5.8 to 51 A, glycan 0 clashes and dSASA 213 to 221 A2. The run.yaml config hash was corrected to 7f81a1d7a1b67a0c. Lane C had 3 documented 404-forever jobs and lane D a missing checkpoint, so both were closed as unexecuted records.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** negative result corroborated by two engines; Mut1 NEEDS_INPUT

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Lane B closed as a negative result matching lane A's conclusion: ipTM 0.27 to 0.29 below the reference 0.32 and Prodigy at best tying -9.2, so AFM does not confidently model this interface and gated CDR redesign does not move the predicted band.

The final verdict was no improvement over the reference from IgDesign (ipTM 0.27 to 0.29 across 15 models, Prodigy -9.1/-8.4/-9.2 versus -9.2, persistence 0/18, 0/22, 0/19, RMSD 5.8 to 51 A, glycan 0 clashes, dSASA 213 to 221 A2), with two independent design engines agreeing, which the chat recorded as strengthening the negative result. Package state on disk: run_002 src with 4 scripts, payloads, registry, manifest and 97-candidate set; results with report, metrics, candidates.csv (97), designed_sequences.fasta (97), shortlist, 3 rank-1 PDBs, raw chemistry/persistence/glycan/Prodigy/verification and benchmark_comparison.csv; task-level Results.md and RUN_INDEX.md updated with both runs. Published Mut1 numbers remained NEEDS_INPUT so all benchmark rows stayed not_comparable. Not established: lanes C and D (epitope_abgen and AgCDR-diff, blocked), any candidate improvement, and any paper reproduction.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-005/reference.md)
- [Run configuration](../../../config/tasks/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc.json)
- [Workflow record](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/workflow.md)
- [Input manifest](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_15933_call_2_recipe_0.py`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/code/inline_native_recipes/message_15933_call_2_recipe_0.py)
- [Run code (`inline_native_recipes/message_15944_call_0_recipe_0.py`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/code/inline_native_recipes/message_15944_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16113_call_1_recipe_0.py`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/code/inline_native_recipes/message_16113_call_1_recipe_0.py)
- [Run code (`inline_native_recipes/message_16207_call_0_recipe_0.py`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/code/inline_native_recipes/message_16207_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16214_call_0_recipe_0.py`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/code/inline_native_recipes/message_16214_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16497_call_0_recipe_0.py`)](../../../runs/TASK-005/run_006_antibmpnn_igdesign_20261114_110418_c0bdfc/code/inline_native_recipes/message_16497_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/specialist_vs_reference.md)
