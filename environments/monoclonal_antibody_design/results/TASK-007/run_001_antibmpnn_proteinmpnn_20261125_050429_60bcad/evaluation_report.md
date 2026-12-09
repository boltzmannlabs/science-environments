# Evaluation report — TASK-007 / run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad

- **Task ID:** `TASK-007` (`task_007_huj3_gp120_fixed_framework_design`)
- **Run ID:** `run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | descriptors move measurably; in-batch parent zero-delta control |
| `workflow_planning` | 1 | Correct | 9.0 | freeze_gate and predeclaration.json before generation; validity gate |
| `workflow_execution` | 1 | Successful | 7.5 | launch recipes repaired twice; complex scoring reserved, not run |
| `outcome` | 1 | Accepted | 7.5 | 14-row shortlist deltas evidenced; no beneficial direction claimed |

## Run context

**Record 1**  Three fixed-backbone huJ3 CDR graphs (AntiBMPNN CDR1, ProteinMPNN CDR3, AntiBMPNN CDR3) scored on PD1 volume, PD2 hydrophilicity and PD3 charge against the parent · specialist.
**Verified session**  `task7_subagent` · `20261125_050429_60bcad`.
**Chat-to-result support**  Yes · record 3.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** descriptors move measurably; in-batch parent zero-delta control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-007-huj3-gp120-fixed-framework-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-007/reference.md), [workflow record](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

In-mask CDR edits on a frozen huJ3 backbone would change the three physicochemical descriptors (PD1 volume, PD2 hydrophilicity, PD3 net charge at pH 7.4) measurably while the framework stayed byte-identical to the parent.

The run used the supplied 121-aa humanized J3 VHH (sha256 ce830e00…) as parent and control; the parent recomputed in-batch gives exactly zero deltas, which served as the C2 no-design control. Two edit masks were defined in parent numbering: G1 CDR1 positions 26–33 (GSIFNQYA, whole segment designable) and G2/G3 CDR3 positions 97, 101, 103–106 with 98–100 (STY) protected. No direction of descriptor change was declared beneficial; the question was whether constrained designs move the descriptors at all under matched conditions.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** freeze_gate and predeclaration.json before generation; validity gate

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad.json), [workflow record](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/workflow.md), [input manifest](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/input_manifest.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/logs/agent_scientist_log.md). Limitations: no `runs/.../code/` scripts retained.

Boltz-2 parent monomer frozen as backbone; three generation graphs with predeclared settings (1000 seqs per graph, batch 10, temperature 0.1, backbone noise 0, seed 37); validity gate; peptides 0.5.0 descriptor computation; predeclared minimal-perturbation rank rule.

The plan built the parent structure with Boltz-2 2.2.1 de novo monomer prediction (single-sequence mode, empty MSA, 3 recycling steps) and froze it under 01_preparation/freeze_gate.json before any generation. The predeclaration (01_preparation/predeclaration.json) fixed 1000 sequences per graph, batch 10, temperature 0.1, backbone noise 0 and seed 37, with AntiBMPNN antibmpnn_020.pt for G1 and G3 and vanilla ProteinMPNN v_48_020.pt for G2. A validity gate required length 121, in-mask-only differences, STY at 98–100, framework byte-identity and deduplication. Descriptors were to be computed with peptides 0.5.0 on CDR1 26–33 and full CDR3 94–110, and the shortlist built by a predeclared minimal-perturbation rank rule.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** launch recipes repaired twice; complex scoring reserved, not run

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/logs/execution_summary.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

G1, G2 and G3 each returned 1000 valid samples but only 4, 14 and 22 unique sequences at temperature 0.1; launch recipes had to be repaired for script/model-path and jsonl-key format; the ledger closed after a controller known_session_ids repair and the shortlist holds 14 rows.

Generation ran on the GPU under the shared lock after two launch-recipe repairs (script and model-path errors, jsonl key and position-type format errors) documented in logs/generation.log and 02_generation/run_generation_fixed.sh; the scientific settings were unchanged. G1 (AntiBMPNN, CDR1) gave 1000 raw and 4 unique valid sequences with 0 parent in-mask recovery; G2 (ProteinMPNN, CDR3 mask) 1000 raw and 14 unique; G3 (AntiBMPNN, CDR3 mask) 1000 raw and 22 unique. The validity gate excluded 0 samples in all three graphs. The ledger ran stages S1–S6, the controller's known_session_ids list had to be repaired so the native runs were attributed correctly, and the shortlist took 14 rows (G1 4, G2 5, G3 5). 05_structures/ was reserved for Boltz-2 complex scoring of new candidates but that step was not run.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** 14-row shortlist deltas evidenced; no beneficial direction claimed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Parent in-mask recovery was 0 for every graph; the 14-row shortlist shows PD deltas versus parent such as G1_c0002 (0.02, -0.12, 0.0) and G2_c0011 (0.0406, 0.0047, -0.997); matched_reference_numeric_gain is false because no beneficial direction was declared.

benchmark_comparison.csv juxtaposes the published Figure 2c top cluster ARSKSTYLSRDSSGYDY (PD1 -0.4271, PD2 0.3253, PD3 0.9881) with the in-batch parent ARSKSTYISYNSNGYDY (-0.2947, 0.2406, 0.9858) and labels the published row as a different sequence, juxtaposition only. Candidate deltas are small: G1_c0002 moves PD1 by 0.02 and PD2 by -0.12, G1_c0001 by -0.01 and -0.065 with PD3 -0.9998, G2_c0011 by 0.0406, 0.0047 and -0.997. matched_reference_finding.json sets matched_reference_numeric_gain false with the note that descriptor differences alone are not wins; base_vs_specialist.json records no packaged base agent run and controlled_harness_superiority_established false. The low unique counts (4/14/22 of 1000) reflect the predeclared temperature-0.1 sampling on a constrained fixed backbone. No structural or affinity measurement was made for the new candidates.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-007-huj3-gp120-fixed-framework-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-007/reference.md)
- [Run configuration](../../../config/tasks/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad.json)
- [Workflow record](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/workflow.md)
- [Input manifest](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-007/run_001_antibmpnn_proteinmpnn_20261125_050429_60bcad/logs/execution_summary.md)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-007/comparisons/specialist_vs_reference.md)
