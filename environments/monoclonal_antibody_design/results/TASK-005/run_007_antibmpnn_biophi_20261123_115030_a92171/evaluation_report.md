# Evaluation report — TASK-005 / run_007_antibmpnn_biophi_20261123_115030_a92171

- **Task ID:** `TASK-005` (`task_005_gal3bp_glycan_aware_interface_refinement`)
- **Run ID:** `run_007_antibmpnn_biophi_20261123_115030_a92171`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | ledger refinement plus recovery questions with named controls |
| `workflow_planning` | 1 | Correct | 9.0 | frozen ledger plus PREP-GATE and conditional recovery graphs |
| `workflow_execution` | 1 | Successful | 8.5 | 17 stages complete; audited return-key migration, 43 tests passed |
| `outcome` | 1 | Accepted | 7.5 | closed complete; Mut1 NOT_ACQUIRED, affinity unresolved |

## Run context

**Record 7**  Linked specialist chat for record 4 · specialist.
**Verified session**  `task5_subagent` · `20261123_115030_a92171`.
**Chat-to-result support**  Yes · record 4.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** ledger refinement plus recovery questions with named controls

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md), [benchmark definition](../../../benchmark/definitions/TASK-005/reference.md), [workflow record](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The specialist campaign asked whether a ledger-driven AntiBMPNN E1-matched refinement with published Mut1 control, followed by a benchmark recovery, could satisfy the task's endpoints and survive independent review and closure checks.

The session (task5_subagent, 20261123_115030_a92171, 2689 messages) was the fresh MAIN for task_005 under antibody-specialist-v2 and monoclonal-main-execution. Its first hypothesis was run_003's: that a reused 40-candidate AntiBMPNN CDR-only library evaluated on a paper-exact-E1 spine for 7 arms (CTRL-REF, CTRL-MUT1, 5 candidates) under 23 endpoints would show E1 engagement and stability comparable to or better than the controls. After closure, the benchmark recovery asked whether the missing humanness endpoint (BM05-01/02) could be computed with BioPhi OASis on the frozen panel and whether the Mut1-bridge and MD/glycan comparisons (BM05-03/04) could be correctly labelled.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** frozen ledger plus PREP-GATE and conditional recovery graphs

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171.json), [workflow record](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/workflow.md), [input manifest](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/input_manifest.json), [run code (`inline_native_recipes/message_41850_call_0_recipe_0.py`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/code/inline_native_recipes/message_41850_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The campaign planned a frozen 17-stage, 23-endpoint ledger through five research workers and an independent reviewer, then a recovery plan of a PREP-GATE, an executable OASis graph and two conditional graphs.

Research (antibody-specialist-v2, delivery intermediate, five approved workers, about 2 h 13 min, 65 findings dispositioned) froze the conventions (E1 paper-exact 16 residues, full-length equal to mature plus 18, Mut1 L58D/Y91D as control only, 7 N-glycosites, humanness as labeled non-coverage) and the plan (sha a79c8cf9) with stages p0-intake, ga-reuse-library, p0-glycan-v2, e-build-arms-v2, e-s1-control-v4, e-tc01 to e-tc05, e-tc10, seqq, netsolp, stabddg, e-md-shortlist-gate, e-tc04-md-v2, e-md-analysis and e-benchmark-csv-v3. The recovery plan (entry sa-0-e1ae86ab, coordinator sa-0-622346b7, antigen researcher sa-0-3fd8e7f6, tool scout sa-0-7f876940, benchmark analyst sa-1-37705cfe, workflow scientist sa-0-c50ad710) returned Graph A (fresh paired-chain OASis on the frozen 7-arm panel plus label repairs), Graph B (conditional on study Mut1 coordinates) and Graph C (Kabat plus IMGT sensitivity), with a PREP-GATE pinning numbering, DB snapshot, aggregation (conservative min of two chains), 10% threshold and paired delta versus CTRL-REF.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** 17 stages complete; audited return-key migration, 43 tests passed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/logs/execution_summary.md), [run code (`inline_native_recipes/message_41850_call_0_recipe_0.py`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/code/inline_native_recipes/message_41850_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

The original run closed with 17 stages complete, 7 x 5 AFM models, 21/21 MD replicas and MolProbity on 7 arms; the recovery ran one OASis job on 14 chain records, and closure needed a ledger return-key migration after 43 tests passed.

Original execution: AntiBMPNN library reused by scientific identity (job 6b001b888113790ff9a8b5d5), 7 arms built with 0 framework edits and E1 RMSD 0.40 to 0.60 A, CTRL-S1 PASS (job 6b045803e20bc548f6f4f2d7, 5/5 on-interface, rank-1 ipTM 0.30), voided submission 6b0456d2 recorded, 7 Multimer jobs, 21/21 MD replicas, MolProbity job 6b05554a274b4c9537b25ec1; the H-bond definition and the Prodigy regex were repaired mid-run and StaB-ddG was dropped after a checked trial. Review sa-0-1e00cc79 passed with corrections, all six applied; check-complete returned complete true. Recovery: one BioPhi OASis 1.0.11 run (kabat/kabat, 10% threshold, DB gzip md5 28fa1813 reverified, under the shared RAM lock) produced XLSX sha 201476e6 and percentiles CTRL-REF 0.291, CTRL-MUT1 0.329, F1-02 0.386, F1-15 0.487, F1-33 0.449, F1-34 0.408, F1-37 0.433; BM05-03/04 were relabelled and E2 untouched. Result review ran sa-0-f067f6b3 to sa-0-3084dba3 to leaf sa-0-80ce0e15 (accept_with_notes) with a fresh confirmation sa-0-6bebbab4. The one closure roadblock (benchmark-analyst return keyed under the alias task5_subagent instead of leaf sa-1-c4a5e0e0) was resolved by a backed-up, audited migrate-return-key API; 43 tests passed and both check-complete and controller closure returned complete true with reasons empty.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** closed complete; Mut1 NOT_ACQUIRED, affinity unresolved

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

The campaign closed complete with G3BP-F1-34 the strongest MD candidate (3.37 A), OASis humanness gain 0.291 to 0.487 for G3BP-F1-15 over CTRL-REF, paper comparisons relabelled not_comparable, and exact Mut1 reproduction left NOT_ACQUIRED.

Original run outcomes: interface contacts 628 to 680 for candidates against 838 for CTRL-REF with 0 salt bridges (D58-K169 about 45 A apart), Prodigy dG -15.8 to -17.0 against CTRL-REF -17.2 and CTRL-MUT1 -17.4, de novo ipTM 0.28 to 0.32 with only G3BP-F1-34 on-E1 (2/5), MD worst-replica iRMSD 3.37 to 6.95 A with G3BP-F1-34 best (persistence 0.644), E1 dSASA 0.0 with 0 glycan clashes. Recovery outcomes: OASis conservative min chain percentile 0.487 for G3BP-F1-15 against 0.291 for CTRL-REF as a matched humanness descriptor only, BM05-03 not_comparable (local A58(D)-C169(K) 44.89 A versus the paper's 50% GaMD-occupancy bridge, no deposited coordinates) and BM05-04 not_comparable_to_paper (GBn2 300 K versus heated hMD; Man5GlcNAc2 versus GlycoSHIELD), with paper values kept source-reported. The ledger held 23 validated stages and 50 dispositioned findings. Not established: experimental immunogenicity, exact Mut1 reproduction (coordinate_acquisition.json NOT_ACQUIRED), humanness from germline identity, and affinity; a prior planning attempt with a path mismatch was archived before the ledger was re-initialized.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-005/reference.md)
- [Run configuration](../../../config/tasks/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171.json)
- [Workflow record](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/workflow.md)
- [Input manifest](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_41850_call_0_recipe_0.py`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/code/inline_native_recipes/message_41850_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_41911_call_0_recipe_0.py`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/code/inline_native_recipes/message_41911_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_41963_call_0_recipe_0.py`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/code/inline_native_recipes/message_41963_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_41969_call_0_recipe_0.py`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/code/inline_native_recipes/message_41969_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_41973_call_0_recipe_0.py`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/code/inline_native_recipes/message_41973_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_41994_call_0_recipe_0.py`)](../../../runs/TASK-005/run_007_antibmpnn_biophi_20261123_115030_a92171/code/inline_native_recipes/message_41994_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/specialist_vs_reference.md)
