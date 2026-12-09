# Evaluation report — TASK-001 / run_001_antibmpnn_20261114_110112_c07285

- **Task ID:** `TASK-001` (`task_001_her2_trastuzumab_interaction_optimization`)
- **Run ID:** `run_001_antibmpnn_20261114_110112_c07285`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 7.5 | unmodified 1N8Z control named; no pre-decided metrics |
| `workflow_planning` | 1 | Correct | 7.5 | matched Boltz2/Prodigy route with checks; no frozen rank rule |
| `workflow_execution` | 1 | Successful | 7.5 | four failed attempts corrected; structures, metrics, shortlist saved |
| `outcome` | 0 | Rejected | 5.0 | retention unverified; shortlist order contradicts stated mean-energy rule |

## Run context

**Record 1**  Full computational run · normal agent.
**Agent Scientist chat**  `task1_1` · `20261114_110112_c07285`. The normal agent planned three routes and completed one in this session.
**Chat-to-result support**  Yes · record 4.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 7.5/10`)

**Score justification:** unmodified 1N8Z control named; no pre-decided metrics

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md), [benchmark definition](../../../benchmark/definitions/TASK-001/reference.md), [workflow record](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Could constrained changes improve the predicted interaction and preserve the reference binding region?

The agent treated the unmodified 1N8Z trastuzumab–HER2 complex as its control. It expected that edits confined to the binding loops could improve predicted interaction while preserving the paired framework and the original binding region.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 7.5/10`)

**Score justification:** matched Boltz2/Prodigy route with checks; no frozen rank rule

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-001/run_001_antibmpnn_20261114_110112_c07285.json), [workflow record](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/workflow.md), [input manifest](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/input_manifest.json), [run code (`stage0_fetch_verify.py`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/code/stage0_fetch_verify.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN fixed-backbone route with matched Boltz2/Prodigy evaluation; AgCDR and IgDesign recorded as non-executed alternatives.

The agent selected AntiBMPNN for the fixed-backbone route. It planned sequence checks and deduplication, followed by Boltz2 predictions and PRODIGY scoring for the candidates and the reference. It also planned to check contact overlap and clashes. AgCDR diffusion would resample the backbone, and the IgDesign editable-position mapping was unverified. The chat recorded both as alternatives without a completed result.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** four failed attempts corrected; structures, metrics, shortlist saved

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/logs/execution_summary.md), [run code (`stage0_fetch_verify.py`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/code/stage0_fetch_verify.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Four AntiBMPNN attempts failed on residue numbering before the fifth produced 40 samples; eight unique candidates plus the reference were evaluated under matched Boltz2/Prodigy settings.

The first four AntiBMPNN attempts failed on residue numbering. The corrected input produced 40 samples, with 38 unique candidates after sequence checks and deduplication. Eight candidates went through matched evaluation alongside unmodified trastuzumab. Boltz2 returned separate heavy-chain and light-chain complexes. After correcting the archive format for PRODIGY, the agent saved the structures, metrics, shortlist and report.

## 4. Outcome — Rejected (`classification: 0`, `regression: 5.0/10`)

**Score justification:** retention unverified; shortlist order contradicts stated mean-energy rule

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Every evaluated candidate beat the reference on light-chain interface confidence, but contact overlap stayed at 0–6.2% and only 8 of 38 variants were evaluated.

All eight evaluated candidates had higher light-chain interface confidence than the reference. Six had more favorable light-chain predicted energy. C008 reached 0.808 versus 0.340 on light-chain interface confidence. The saved shortlist placed C005 first, although the energy values do not reproduce that order under the stated mean-energy rule. Contact overlap was only 0–6.2%, and only eight of the 38 unique variants had matched structural evaluation. Retention of the original binding region therefore stayed unverified. The published benchmark used a different scoring protocol.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-001/reference.md)
- [Run configuration](../../../config/tasks/TASK-001/run_001_antibmpnn_20261114_110112_c07285.json)
- [Workflow record](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/workflow.md)
- [Input manifest](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/logs/execution_summary.md)
- [Run code (`stage0_fetch_verify.py`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/code/stage0_fetch_verify.py)
- [Run code (`stage0b_fix_numbering.py`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/code/stage0b_fix_numbering.py)
- [Run code (`stage1_prep_input.py`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/code/stage1_prep_input.py)
- [Run code (`stage2_verify_mask.py`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/code/stage2_verify_mask.py)
- [Run code (`stage3_payloads.py`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/code/stage3_payloads.py)
- [Run code (`stage4_extract_confidence.py`)](../../../runs/TASK-001/run_001_antibmpnn_20261114_110112_c07285/code/stage4_extract_confidence.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/specialist_vs_reference.md)
