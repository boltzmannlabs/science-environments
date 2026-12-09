# Evaluation report — TASK-015 / run_009_igdesign_abb2_20261128_051909_472466

- **Task ID:** `TASK-015` (`task_015_il36r_igdesign_cdr_redesign`)
- **Run ID:** `run_009_igdesign_abb2_20261128_051909_472466`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | qualified ABB2 answer beside the unmodified reference |
| `workflow_planning` | 1 | Correct | 9.0 | masks and settings frozen before generation |
| `workflow_execution` | 1 | Successful | 7.5 | ranking prose inconsistent with shortlist.csv; NLL direction deferred |
| `outcome` | 1 | Accepted | 7.5 | report section 5 ranking inconsistency retained uncorrected |

## Run context

**Record 9**  Linked specialist phase-1 chat for record 6 · specialist.
**Verified session**  `task15_subagent` · `20261128_051909_472466`.
**Chat-to-result support**  Yes · record 6.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** qualified ABB2 answer beside the unmodified reference

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-015/reference.md), [workflow record](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Genuine local IgDesign (pinned 70431eef, fp16) and hosted AntiBMPNN could generate Spesolimab HCDR variants on the 6U6U Fv, and a local ABB2 evaluation of a 13-member panel against the experimental crystal would give a qualified structural answer while the hosted Boltz2 queue stayed pending.

The phase-1 specialist execution (`run_001_subagent_20261128T051639Z`) asked whether the five pinned inputs (task definition, benchmark reference, ENVIRONMENT_SPEC, `6u6u.pdb`, `Spesolimab-IL36R.csv`) and a frozen `stage_manifest_frozen.json` could support four generation routes and a matched ABB2 evaluation beside the unmodified reference, with native VL preserved byte-for-byte in every candidate and the native heavy CDRs GYSFTSSW / INPGNVRT / TVVFYGEPYFPY as the recovery target.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** masks and settings frozen before generation

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-015/run_009_igdesign_abb2_20261128_051909_472466.json), [workflow record](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/workflow.md), [input manifest](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/input_manifest.json), [run code (`inline_native_recipes/message_64765_call_0_recipe_0.py`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/code/inline_native_recipes/message_64765_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Shared preparation (five pinned inputs verified against `input_pins.json`, masks and settings frozen before generation, `complex_hlr_6u6u.pdb` rebuilt byte-identical, sha 0c41871e…) and five workflows: W1/W2 IgDesign HCDR3-only and HCDR123 masked reconstruction (seed 0, light-chain and antigen conditioning on, predict_light false, 1-shot plus best-of-100); W3/W4 hosted AntiBMPNN with masks H 97–108 and H 26–33/51–58/97–108 at 40 sequences each (antibmpnn_020, temperature 0.1, backbone noise 0); W5 qualified local ABB2 structural evaluation of a 13-member panel (reference plus top-3 distinct per route) with Task15-matched scRMSD.

Numbering was declared as PDB author/positional on the full H chain with no Kabat/IMGT/ANARCI scheme; editable VH 0-based positions were HCDR1 25–32, HCDR2 50–57, HCDR3 96–107. Every candidate was to be checked against its declared mask.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** ranking prose inconsistent with shortlist.csv; NLL direction deferred

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/logs/execution_summary.md), [run code (`inline_native_recipes/message_64765_call_0_recipe_0.py`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/code/inline_native_recipes/message_64765_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

W1/W2 produced 1-shot and 100-sample pools for each scope; W3 returned 40 designed VH (24 distinct) and W4 40 (all distinct), all with native VL; AntiBMPNN showed 0 outside-mask edits across the 80 sequences and all VH 119 aa. IgDesign launch-interface path defects and one genuine co-tenant GPU OOM were repaired through versioned ledger stage replacements with full receipts; no scientific computation was altered. W5 produced 13 genuine ABB2 rank-0 unrefined Fv models with Task15-matched scRMSD.

Phase-1 ABB2 results: native 0.4611 Å (gate PASS), best candidate 0.5210 Å, a valid negative preserved unchanged; the prior `report.md` §5 ranking prose was inconsistent with the strictly increasing `shortlist.csv` Fv column, and the NLL direction (lower is better) was applied only in the later alternatives phase. Boltz2 external queue remained partial/blocked and no value was used. The `run_009` archive read the session and set `related_scientific_runs` to `run_006_specialist_20261130` as the original package for this exact native session.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** report section 5 ranking inconsistency retained uncorrected

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Phase-1 endpoints: IgDesign HCDR3 1-shot 0.5833 / best-of-100 0.8333; HCDR123 1-shot 0.75/0.625/0.583, per-CDR maxima 1.00/0.75/0.83; AntiBMPNN 80/80 mask-verified with zero outside-mask edits; ABB2 13-member panel with native 0.4611 Å and best candidate 0.5210 Å (no candidate below native); Boltz2 UNAVAILABLE.

The `run_009` record is `status=partial`, `original_status=cli_close`, `evidence_type=execution_record_archive`, `record_kind=native_chat_archive`, with lineage "New archive view of an existing conversation; not a new candidate-generation or benchmark run." What it concretely holds is the phase-1 report (`il36r_results/report.md`) that record 6's alternatives phase used as its baseline, plus the frozen manifest, pinned inputs and stage receipts. Not established from this record: ABB3 numbers, the alternatives-phase arms, any Boltz2 value, affinity or function.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-015/reference.md)
- [Run configuration](../../../config/tasks/TASK-015/run_009_igdesign_abb2_20261128_051909_472466.json)
- [Workflow record](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/workflow.md)
- [Input manifest](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_64765_call_0_recipe_0.py`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/code/inline_native_recipes/message_64765_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66709_call_0_recipe_0.py`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/code/inline_native_recipes/message_66709_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66715_call_0_recipe_0.py`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/code/inline_native_recipes/message_66715_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66727_call_0_recipe_0.py`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/code/inline_native_recipes/message_66727_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66733_call_0_recipe_0.py`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/code/inline_native_recipes/message_66733_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_66742_call_0_recipe_0.py`)](../../../runs/TASK-015/run_009_igdesign_abb2_20261128_051909_472466/code/inline_native_recipes/message_66742_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/specialist_vs_reference.md)
