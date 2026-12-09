# Evaluation report — TASK-004 / run_008_abflow_20261123_115029_bbbb5c

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_008_abflow_20261123_115029_bbbb5c`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | Realization question with withheld native and exposure record |
| `workflow_planning` | 1 | Correct | 8.5 | Frozen endpoint definitions, reviewer-defined geometric identity gate |
| `workflow_execution` | 1 | Successful | 7.5 | All stages ran; every candidate failed geometry; honest UNAVAILABLEs |
| `outcome` | 1 | Accepted | 7.0 | Partial closure with precise blocker; no waiver claimed |

## Run context

**Record 8**  Full-atom recovery attempt · specialist.
**Chat-to-result support**  Partial · record 9.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Realization question with withheld native and exposure record

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [result package report](REPORT.md). Limitations: no `workflow.md` retained; no execution logs retained; hypothesis evidence is limited to archived configuration/code/report metadata.

The recovery asked whether the 32 frozen H3 sequences from run_007 could be realized as valid candidate-specific full-atom complexes so that the original full-atom and interface endpoints (EP3-EP7) could be computed.

The user reopened task_004 on 2026-11-26 (ledger benchmark_recovery_20261126T050919Z, plan sha 75778061) to address four issues: BM04-01 missing candidate structures and interface metrics, BM04-02 the agcdr gap negative, BM04-03 poor reconstruction and BM04-04 single-case versus aggregate framing. The hypothesis was that injecting each frozen H3 into its own full-atom bridge complex and folding with AbFlow CSP (WF4-A), or running AbFlow co-design on the non-native bridge (WF4-B), would yield physically valid candidate complexes for DockQ, contacts and all-atom lDDT. Native H3 and pose stayed withheld from all generation inputs; prior-chat exposure was recorded.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Frozen endpoint definitions, reviewer-defined geometric identity gate

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_008_abflow_20261123_115029_bbbb5c.json), [input manifest](../../../runs/TASK-004/run_008_abflow_20261123_115029_bbbb5c/input_manifest.json). Limitations: no `workflow.md` retained; no `runs/.../code/` scripts retained.

The workflow was a five-stage recovery ledger with endpoint definitions frozen before outcomes and a reviewer-defined geometric identity gate.

S0 intake verified 4 hashes; S1 injection prepared 32 valid inputs; S2 ran CSP folds of all 32 injected complexes under both shared locks; S3 applied the identity and distinctness gate (reviewer rev.tr4.01 geometric identity: CA-CA bond bounds); WF4-B ran paratope_centric_design.ckpt co-design (struct_only=False) on the non-native bridge; S4 computed endpoints under definitions frozen pre-outcome in endpoint_definitions.json (radius 15 A, DockQ v1 only, clash 2.0 A, contact 6.6 A). BM04-02 and BM04-03 were preserved as historical negatives without retry, and comparison.csv kept 5BV7 numbers as context bands against 60-case aggregates.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** All stages ran; every candidate failed geometry; honest UNAVAILABLEs

**Evidence & limitations:** Cited: [provenance record](provenance.json), [result package report](REPORT.md). Limitations: no execution logs retained in `runs/.../logs/`; underlying run `execution_status` is `partial` in `provenance.json`.

All 32 injected CSP folds and the WF4-B co-design output failed the geometry gate (bonds as short as 0.07 A), so every structural and interface endpoint was recorded UNAVAILABLE rather than zero.

The injection adapter verified 32/32 inputs with 0 failures and only H3 residue names changed; the 32 AbFlow CSP folds (about 3 min) all failed the geometric identity gate with about 7 CA-CA bonds under 2.5 A per candidate (minimum 0.07 A). The WF4-B co-design (paratope_centric_design.ckpt fcc614dc, struct_only=False) also failed geometry with one bond at 1.47 A and one at 35.42 A. S3 excluded all candidates on identity/distinctness. Sequence endpoints were recovered per candidate: AAR mean 0.2665 and max 0.3158, CAAR mean 0.1667 and max 0.1667, 0 identity-to-native. EP3a-c, EP4 TM, EP5 all-atom, EP6 DockQ v1 and EP7 contacts/clashes were recorded UNAVAILABLE with explicit reasons; EP8 was partial (out-of-window edits zero by construction, geometry invalid) and EP9 passed.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** Partial closure with precise blocker; no waiver claimed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [archived run metadata](run.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory.

The recovery closed partial: sequence endpoints recovered (AAR 0.2665/0.3158, CAAR 0.1667) while every full-atom and interface endpoint stayed UNAVAILABLE because no valid candidate-specific complex exists.

The comparison CSV records AAR 0.2665 against the published 60-case mean 0.4234 (SD 0.1334) and CAAR 0.1667 against 0.2824 (SD 0.2037), with TM-score, lDDT-allatom, RMSD, DockQ v1 and contacts all marked UNAVAILABLE (invalid structures). The exact blocker is that both qualified H3-bearing generation routes on this case produced collapsed H3 geometry; the prior shared-fold values (TM 0.109, lDDT-bb 0.667, EP3a 54.4 A) are not candidate-specific and remain historical negative evidence only. Not established: any candidate-specific structure or interface metric, DockQ v2 (not installed), a full-atom reproduction claim, and any LCAT binding or agonism; the original full-atom objective is a capability/input blocker, not a waiver.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_008_abflow_20261123_115029_bbbb5c.json)
- [Input manifest](../../../runs/TASK-004/run_008_abflow_20261123_115029_bbbb5c/input_manifest.json)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/specialist_vs_reference.md)
