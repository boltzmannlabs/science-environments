# Evaluation report — TASK-007 / run_003_antibmpnn_boltz2_20261125_050429_60bcad

- **Task ID:** `TASK-007` (`task_007_huj3_gp120_fixed_framework_design`)
- **Run ID:** `run_003_antibmpnn_boltz2_20261125_050429_60bcad`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | gated outputs show PD shifts; in-batch parent control |
| `workflow_planning` | 1 | Correct | 8.5 | gate spec, descriptor env, predeclared rank, S1-S6 review |
| `workflow_execution` | 1 | Successful | 8.0 | 4/14/22 gated, 160 rows, ledger closed after ids repair |
| `outcome` | 1 | Accepted | 7.5 | descriptor deltas evidenced; complex-scoring endpoint not run |

## Run context

**Record 3**  Validity gating, descriptor computation and ledger closure for the three huJ3 graphs: 4/14/22 unique valid sequences, 14-row shortlist, S1–S6 stages, controller known_session_ids repair · specialist.
**Verified session**  `task7_subagent` · `20261125_050429_60bcad`.
**Chat-to-result support**  Yes · record 1.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** gated outputs show PD shifts; in-batch parent control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-007-huj3-gp120-fixed-framework-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-007/reference.md), [workflow record](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The raw Nov 24 generation outputs, once gated and scored with peptides 0.5.0 under matched conditions, would show measurable PD1/PD2/PD3 shifts from the parent with zero framework changes.

The session resumed from the Nov 24 state with the hypothesis that the 1000-sequence-per-graph outputs already on disk could be validity-gated and descriptor-scored without regeneration. The parent recomputed in-batch was the control for zero deltas. The expectation was that a fixed-backbone, temperature-0.1 sampler would yield few unique in-mask variants and that those variants would differ from the parent on at least one descriptor.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** gate spec, descriptor env, predeclared rank, S1-S6 review

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad.json), [workflow record](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/workflow.md), [input manifest](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/input_manifest.json), [run code (`inline_native_recipes/message_53038_call_0_recipe_0.py`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/code/inline_native_recipes/message_53038_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Validity gate (length 121, in-mask-only, STY 98–100 protected, framework byte-identity, dedup with counts); peptides 0.5.0 descriptors on CDR1 26–33 and full CDR3 94–110; predeclared minimal-perturbation rank rule; ledger S1–S6 with independent review; Boltz-2 complex scoring reserved for new candidates.

The gate was specified in 03_validity/validity_report.json terms. Descriptors were to be computed with peptides 0.5.0 under the igdesign environment for the parent and every unique variant, separately for CDR1 and full CDR3. The shortlist rule was the predeclared minimal-perturbation rank across the three deltas. The ledger defined six stages S1–S6 (preparation, generation, validity, descriptors, shortlist, bundle) and closure required an independent review through the saved hierarchy; the controller's known_session_ids list had to match the native runs.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 4/14/22 gated, 160 rows, ledger closed after ids repair

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/logs/execution_summary.md), [run code (`inline_native_recipes/message_53038_call_0_recipe_0.py`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/code/inline_native_recipes/message_53038_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

G1/G2/G3 gated to 4/14/22 unique valid sequences with 0 parent in-mask recovery and 0 samples excluded; descriptors computed; 160 candidate rows / 40 unique; shortlist 14 rows (G1 4, G2 5, G3 5); ledger S1–S6 completed after the known_session_ids repair; Boltz-2 complex scoring of new candidates was not run.

The validity gate passed all raw samples in each graph (0 excluded) and deduplicated to 4 (G1), 14 (G2) and 22 (G3) unique sequences, none identical to the parent in the mask. The descriptor table holds 160 candidate rows over 40 unique sequences. The shortlist took 14 rows by the predeclared rule. The ledger ran S1–S6; the controller's known_session_ids list was repaired so each stage pointed at the correct native run, and the review was recorded. The frozen parent Boltz-2 monomer scored pTM 0.9589, mean pLDDT 0.945 and confidence 0.9478. 05_structures/ was reserved for Boltz-2 complex prediction of new candidates but that step was not executed; the complex ipTM values 0.9564 (cdr1_u03) and 0.9569 (cdr3_s044) in report.md belong to the earlier reference workflow's candidates, not to the new graphs.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** descriptor deltas evidenced; complex-scoring endpoint not run

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Descriptor deltas versus parent were small (for example G1_c0002 0.02/-0.12/0.0 and G2_c0011 0.0406/0.0047/-0.997); no beneficial direction was declared, so matched_reference_numeric_gain is false and no structural or affinity claim exists for the new candidates.

The 14-row shortlist is the deliverable; its deltas are recorded in benchmark_comparison.csv alongside the published Figure 2c cluster (PD1 -0.4271, PD2 0.3253, PD3 0.9881) and the in-batch parent (-0.2947, 0.2406, 0.9858), labelled juxtaposition only. matched_reference_finding.json states that descriptor differences alone are not wins and sets confirmed_paper_equivalent_benchmark_win false; base_vs_specialist.json records status no_packaged_base_agent_run with controlled_harness_superiority_established false and matched_antibody_reference_gain false. The Boltz-2 complex assessment that would have tested gp120 engagement of the new variants was not run, and no experimental affinity was measured.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-007-huj3-gp120-fixed-framework-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-007/reference.md)
- [Run configuration](../../../config/tasks/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad.json)
- [Workflow record](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/workflow.md)
- [Input manifest](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_53038_call_0_recipe_0.py`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/code/inline_native_recipes/message_53038_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53045_call_0_recipe_0.py`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/code/inline_native_recipes/message_53045_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53047_call_0_recipe_0.py`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/code/inline_native_recipes/message_53047_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53049_call_0_recipe_0.py`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/code/inline_native_recipes/message_53049_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53051_call_0_recipe_0.py`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/code/inline_native_recipes/message_53051_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_53053_call_0_recipe_0.py`)](../../../runs/TASK-007/run_003_antibmpnn_boltz2_20261125_050429_60bcad/code/inline_native_recipes/message_53053_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-007/comparisons/specialist_vs_reference.md)
