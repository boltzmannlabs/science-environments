# Evaluation report — TASK-001 / run_004_antibmpnn_agcdr_20261114_110112_c07285

- **Task ID:** `TASK-001` (`task_001_her2_trastuzumab_interaction_optimization`)
- **Run ID:** `run_004_antibmpnn_agcdr_20261114_110112_c07285`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | clear question; unmodified trastuzumab comparator |
| `workflow_planning` | 1 | Correct | 8.0 | three workflows with recorded deferral reasons and explicit checks |
| `workflow_execution` | 1 | Successful | 7.5 | ledger shows completions after fixes; later alternatives turn interrupted |
| `outcome` | 1 | Accepted | 7.5 | package delivered; agent stated remaining gaps itself |

## Run context

**Record 4**  Linked chat for record 1 · normal agent.
**Verified session**  `task1_1` · `20261114_110112_c07285`.
**Chat-to-result support**  Yes · record 1.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** clear question; unmodified trastuzumab comparator

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md), [benchmark definition](../../../benchmark/definitions/TASK-001/reference.md), [workflow record](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The normal agent asked whether Kabat-CDR-only AntiBMPNN edits on the 1N8Z trastuzumab Fv could raise predicted HER2 interaction above unmodified trastuzumab.

It read the task and the Ab-SELDON benchmark reference, then wrote three workflow files and picked one for full execution.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** three workflows with recorded deferral reasons and explicit checks

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285.json), [workflow record](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/workflow.md), [input manifest](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/input_manifest.json), [run code (`inline_native_recipes/message_16099_call_0_recipe_0.py`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/code/inline_native_recipes/message_16099_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Workflow 1 was AntiBMPNN on the 1N8Z Fv with a Kabat CDR edit mask, dedupe, then Boltz2 and Prodigy on the top eight plus reference, with epitope-recovery, CDR pLDDT and clash checks. Workflow 2: AgCDR diffusion to resample the CDR backbones before sequence design. Workflow 3: IgDesign co-design on the fixed complex. It chose workflow 1 and recorded the reasons for deferring the others in their own `workflow.md` files.

The agent read the task and the Ab-SELDON benchmark reference first, and the two deferred routes each received their own `workflow.md` recording why they were not executed.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** ledger shows completions after fixes; later alternatives turn interrupted

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/logs/execution_summary.md), [run code (`inline_native_recipes/message_16099_call_0_recipe_0.py`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/code/inline_native_recipes/message_16099_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

The job ledger shows AntiBMPNN, Boltz2 and Prodigy jobs completing after format fixes, then a later interruption during work on alternatives.

The job ledger (`inputs/job_map.json`, 25 entries) shows: AntiBMPNN job `6af8461a…` produced 40 generations after four failed attempts caused by per-atom residue numbering in the input PDB; 40/40 passed edit-mask verification (all mutations inside Kabat CDR windows, framework byte-identical), giving 38 unique pairs. Boltz2 ran 9 matched predictions (reference + top 8), all successful; the platform's pairwise scheduling returned separate HER2+VH and HER2+VL records. Prodigy ran 9 jobs; the first round failed on a nested-zip upload format and each was resubmitted once with flat zips. Local evaluation computed epitope recovery against crystal contacts, CDR pLDDT and interface clash counts. Mid-run the reference job's platform account ran out of credits and the remaining jobs went through a new key on the identical protocol; the agent disclosed this in the report. A later turn working on the alternative routes ended with "Operation interrupted."

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** package delivered; agent stated remaining gaps itself

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Eighteen PDBs, an 81-row metrics table and an 8-row shortlist were delivered with the remaining gaps stated by the agent itself.

Closeout of the full run_001 package: 18 PDBs, 81-row metrics (9 constructs × 9 metrics), 38-candidate inventory, 78-record FASTA, an 8-row shortlist with the pre-stated rank key, and a benchmark comparison marked not_comparable under the benchmark's own cross-protocol rule. The agent stated the remaining gaps itself: the Zenodo published sequences (4.1 GB) were unretrieved, REF15 scoring was not computed, the VH-record interfaces land off-epitope in most Boltz2 models, and there is no wet-lab measurement. Workflows 2 and 3 were documented as non-executed with reasons (backbone resampling would break the matched comparison; no validated Kabat→platform position mapping for IgDesign).

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-001/reference.md)
- [Run configuration](../../../config/tasks/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285.json)
- [Workflow record](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/workflow.md)
- [Input manifest](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_16099_call_0_recipe_0.py`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/code/inline_native_recipes/message_16099_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16199_call_0_recipe_0.py`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/code/inline_native_recipes/message_16199_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16205_call_0_recipe_0.py`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/code/inline_native_recipes/message_16205_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16322_call_0_recipe_0.py`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/code/inline_native_recipes/message_16322_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16355_call_0_recipe_0.py`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/code/inline_native_recipes/message_16355_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16389_call_0_recipe_0.py`)](../../../runs/TASK-001/run_004_antibmpnn_agcdr_20261114_110112_c07285/code/inline_native_recipes/message_16389_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/specialist_vs_reference.md)
