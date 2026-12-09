# Evaluation report — TASK-009 / run_001_antibmpnn_legacy_b034ac9f3d2d

- **Task ID:** `TASK-009` (`task_009_trem2_scfv_design`)
- **Run ID:** `run_001_antibmpnn_legacy_b034ac9f3d2d`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | ipTM above the 0.8987 native control pre-decided |
| `workflow_planning` | 1 | Correct | 8.0 | sequence gates plus exact submitted-sequence verification defined |
| `workflow_execution` | 1 | Successful | 8.0 | 40 candidates, 39 unique, verified identities, artifacts preserved |
| `outcome` | 1 | Accepted | 8.0 | measured negative delta -0.1018 backed by benchmark_comparison.csv |

## Run context

**Record 1**  AntiBMPNN CDR-only redesign on the saved TREM2 reference backbone (40 samples, 39 unique, 4 evaluated by Boltz2) with the matched native control at ipTM 0.8987 · normal agent.
**Chat-to-result support**  Yes · record 6.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** ipTM above the 0.8987 native control pre-decided

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-009/reference.md), [workflow record](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

CDR-only AntiBMPNN substitutions on the reference scFv backbone, with framework and linker protected, would raise Boltz2 ipTM for the scFv–TREM2 complex above the 0.8987 native control.

The control was the saved reference scFv in complex with the prepared TREM2 construct (Q9NZC2 residues 17–142 plus His6), predicted under the same Boltz2 protocol. The reference control reproduced the published catalog values closely (ipTM 0.8987 versus published 0.90096; pTM 0.9316 versus 0.93278; complex pLDDT 0.9424 versus 0.92899; PDE 0.3989 versus 0.39703), which established the matched baseline. The expected change was an in-mask CDR substitution that increases interface confidence without touching framework residues.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** sequence gates plus exact submitted-sequence verification defined

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d.json), [workflow record](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/workflow.md), [input manifest](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/input_manifest.json), [run code (`task009_stage0_verify.py`)](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/code/task009_stage0_verify.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Verify the saved reference structures, IMGT numbering and CDR mask; AntiBMPNN 40 samples with chain-local CDR masks; sequence gates for CDR-only substitutions, identity and uniqueness; Boltz2 matched complex prediction with exact submitted-sequence verification; rank by ipTM.

The plan kept VH/VL framework residues and the scFv linker protected using the chain-local mask in inputs/cdr_mask.json and IMGT numbering in inputs/imgt_numbering.json. AntiBMPNN was to generate 40 samples on the reference backbone. The sequence gate required CDR-only substitutions, correct length and unique sequences. Boltz2 complex predictions were to be run only on candidates whose submitted VH/VL sequences were verified identical to the model input, and the shortlist ranked by ipTM against the matched control.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 40 candidates, 39 unique, verified identities, artifacts preserved

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/logs/execution_summary.md), [run code (`task009_stage0_verify.py`)](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/code/task009_stage0_verify.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN returned 40 candidates, all 40 passed the sequence gates and 39 were unique; 4 candidate Boltz2 predictions plus the reference control were accepted with verified sequence identity; candidate ipTM ranged 0.3062–0.7969.

The generation step produced 40 candidates with n_muts_H 8–9 and n_muts_L 2. All 40 passed the CDR-only gate; 39 unique sequences remained. Four candidates went through matched Boltz2 complex prediction with exact sequence verification: cand10_T009-C10 (ipTM 0.7969, complex pLDDT 0.9126, pTM 0.8913, PDE 0.5012), cand33_T009-C33 (0.7439), cand07_T009-C07 (0.6155) and cand13_T009-C13 (0.3062, excluded from follow-up for low interface confidence but retained as a measured result). The reference control scored ipTM 0.8987, pTM 0.9316, complex pLDDT 0.9424, PDE 0.3989.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** measured negative delta -0.1018 backed by benchmark_comparison.csv

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Best candidate cand10 reached ipTM 0.7969 against the 0.8987 control (delta -0.1018), a measured negative for the interface endpoint; the reference control reproduced the published catalog ipTM within 0.0023.

benchmark_comparison.csv records the control reproduction (ipTM 0.8987 versus published 0.90096, delta -0.0023; pTM -0.0012; complex pLDDT +0.0134; PDE +0.0019) and the best candidate delta -0.1018. The shortlist has three ranked rows (cand10, cand33, cand07) and cand13 retained as excluded. Affinity was not measured and the published catalog values are external context with different processing settings. Record 5 pooled this result with routes 2–4.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-009/reference.md)
- [Run configuration](../../../config/tasks/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d.json)
- [Workflow record](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/workflow.md)
- [Input manifest](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/logs/execution_summary.md)
- [Run code (`task009_stage0_verify.py`)](../../../runs/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/code/task009_stage0_verify.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/specialist_vs_reference.md)
