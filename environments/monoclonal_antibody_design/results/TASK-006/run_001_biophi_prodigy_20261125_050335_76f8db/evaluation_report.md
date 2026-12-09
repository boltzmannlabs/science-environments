# Evaluation report — TASK-006 / run_001_biophi_prodigy_20261125_050335_76f8db

- **Task ID:** `TASK-006` (`task_006_vhh_ha_rsv_fixed_framework_design`)
- **Run ID:** `run_001_biophi_prodigy_20261125_050335_76f8db`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | OASis above 0.6134 parent; decoy specificity; parent control |
| `workflow_planning` | 1 | Correct | 9.0 | predeclared mean-rank rule; stage gates requiring validated artifacts |
| `workflow_execution` | 1 | Successful | 8.0 | threading rebuilt; parser and Aggrescan3D fixed; review accepted |
| `outcome` | 1 | Accepted | 7.5 | OASis gain evidenced; dG unimproved, no controlled comparison |

## Run context

**Record 1**  AntiBMPNN/PPIFlow VHH panel scored on humanness, aggregation, interface energy and HA-versus-RSV specificity · specialist.
**Verified session**  `task6_subagent` · `20261125_050335_76f8db`.
**Chat-to-result support**  Yes · record 3.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** OASis above 0.6134 parent; decoy specificity; parent control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-006-vhh-ha-rsv-fixed-framework-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-006/reference.md), [workflow record](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

CDR-only redesign of the 3EAK VHH scaffold, frozen for HA and for the RSV A305 epitope, should raise OASis humanness above the 0.6134 parent while keeping PRODIGY on-target dG near the -17.1 kcal/mol HA parent.

The campaign treated the matched 3EAK scaffold parent (OASis Identity 0.6134, Aggrescan3D native mean -0.5044, PRODIGY on-target dG -17.1 for HA and -15.9 for RSV) as its control. Two tracks were run: an HA scaffold campaign and an RSV campaign that reused the same scaffold with the RSV post-fusion glycoprotein A305 epitope. The expected change was an in-mask CDR sequence change that moves humanness toward the therapeutic range without worsening the aggregation or interface-energy descriptors; a decoy antigen was used to measure specificity as dG(on-target) minus dG(decoy).

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** predeclared mean-rank rule; stage gates requiring validated artifacts

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db.json), [workflow record](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/workflow.md), [input manifest](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/input_manifest.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/logs/agent_scientist_log.md). Limitations: no `runs/.../code/` scripts retained.

AntiBMPNN frozen-backbone CDR generation on the fixed scaffold, then OASis, SAP, Aggrescan3D 2.0, BioPhi and PRODIGY scoring with a predeclared mean-rank selection rule.

The plan fixed the scaffold backbone and let AntiBMPNN edit only the CDR loops, with a separate PPIFlow branch generating nanobodies de novo. Evaluation covered OASis Identity (humanness), SAP and Aggrescan3D 2.0 (aggregation), BioPhi (specificity against the decoy panel) and PRODIGY on-target and decoy dG. The selection rule was predeclared on 2026-11-25T07:25Z as a mean rank across humanness, aggregation, interface energy and specificity, applied per campaign (HA and RSV). A separate evaluation ledger defined stage gates S_candidate, S_property, S_specificity and S_bundle, each requiring validated artifacts before aggregation.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** threading rebuilt; parser and Aggrescan3D fixed; review accepted

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/logs/execution_summary.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The Nov 24 session generated 10 HA and 10 RSV-A305 PPIFlow nanobodies and 16 AntiBMPNN sequences (platform job 6b05ed30…), then the Nov 25 session rebuilt the threading structure, fixed the PRODIGY parser after 8 no-contact failures and produced 108 scores over 53 complex pairs.

PPIFlow generation on Nov 24 yielded 10 HA sequences and 10 RSV-A305 sequences; the RSV-B456 epitope run failed and was dropped. AntiBMPNN platform job 6b05ed30… returned 16 sequences, which became antibmpnn_00 to antibmpnn_15. The Nov 25 session reused these sequences without regenerating. It first rebuilt the VHH structure by threading the designed CDRs onto the fixed scaffold because the original threading output was invalid, then ran PRODIGY on 53 complex pairs: the first pass produced 106 scores (98 ok, 8 no_contacts), and after a parser fix the final set held 108 scores (100 ok, 8 no_contacts). OASis was run against a 23 GB reference database; Aggrescan3D 2.0 initially failed on 37 backbone-only inputs and passed 37/37 after the fix; BioPhi supplied the specificity split. Five stages were validated, 58 findings were disposed and the review leaf sa-0-ea07211d returned accept_with_notes under coordinator sa-0-b3311c3b.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** OASis gain evidenced; dG unimproved, no controlled comparison

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

OASis Identity rose from 0.6134 to 0.7143 for antibmpnn_10 and the shortlist holds 5 HA and 5 RSV candidates, but PRODIGY on-target dG did not improve and no controlled comparison or published win was established.

The matched-reference finding records OASis Identity 0.6134 to 0.7143 for antibmpnn_10 under the BioPhi convention with the 3EAK scaffold as control, so matched_reference_numeric_gain is true on that one descriptor. Aggrescan3D native mean moved from -0.5044 to -0.4808 for the same candidate (slightly worse; lower is preferred) and PRODIGY on-target dG was -17.3 versus -17.1 for HA (not improved) and -15.9 versus -15.9 for RSV (unchanged). The HA shortlist is led by antibmpnn_11 (mean rank 4.5, on-target -18.9, decoy -15.2, specificity delta 3.7 kcal/mol) and the RSV shortlist by antibmpnn_14 (on-target -15.7, decoy -16.0, delta -0.3). The PPIFlow nanobodies scored far weaker PRODIGY on-target values (HA -5.0 to -7.8, RSV -6.0 to -9.0) than the AntiBMPNN branch. base_vs_specialist.json lists no packaged base agent run, controlled_harness_superiority_established is false and published_benchmark_superiority_confirmed is false; experimental affinity was not measured.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-006-vhh-ha-rsv-fixed-framework-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-006/reference.md)
- [Run configuration](../../../config/tasks/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db.json)
- [Workflow record](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/workflow.md)
- [Input manifest](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-006/run_001_biophi_prodigy_20261125_050335_76f8db/logs/execution_summary.md)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-006/comparisons/specialist_vs_reference.md)
