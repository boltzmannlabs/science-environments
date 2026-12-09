# Evaluation report — TASK-003 / run_008_antibmpnn_igdesign_20261119_164110_1c7d08

- **Task ID:** `TASK-003` (`task_003_pd1_framework_guided_cdr_design`)
- **Run ID:** `run_008_antibmpnn_igdesign_20261119_164110_1c7d08`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | Three-generator hypothesis with matched comparators and frozen evaluation |
| `workflow_planning` | 1 | Correct | 9.0 | Frozen protocol with timestamp, hierarchy, twelve dispatched child runs |
| `workflow_execution` | 1 | Successful | 8.5 | 720 poses zero failures; disclosed driver fixes; two audit repairs |
| `outcome` | 1 | Accepted | 8.0 | 33/46 above H965 evidenced; aggregates and function unestablished |

## Run context

**Record 8**  Earlier specialist campaign · specialist.
**Verified session**  `task3_1_subagent` · `20261119_164110_1c7d08`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Three-generator hypothesis with matched comparators and frozen evaluation

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-003/reference.md), [workflow record](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Three mechanistically distinct CDR generators on a Protenix-positioned PD-1 complex was expected to yield candidates whose Protenix ipTM exceeds the matched H965 and D12 comparators.

The run's hypothesis was that W1 AntiBMPNN (fixed-backbone inverse folding), W2 IgDesign (ESM-2 3B LMDesign CDR redesign) and W3 DiffAb (SE(3) multi-CDR codesign), all on the same humanized IGHV3-23*01/IGKV1-5*01 framework positioned on PD-1 by a local Protenix stage-0 pose, would produce framework-compliant candidates that score above the published H965 and D12 comparators under a frozen Protenix-plus-Boltz-2 evaluation. The antigen was the PD-1 extracellular construct, the epitope was the 26-residue 4ZQK PD-L1 footprint, and the expected deliverable was a 10-member shortlist with metrics, benchmark comparison and report.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** Frozen protocol with timestamp, hierarchy, twelve dispatched child runs

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08.json), [workflow record](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/workflow.md), [input manifest](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/input_manifest.json), [run code (`research/build_dossier_json.py`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/code/research/build_dossier_json.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The coordinator dispatched 12 child runs across five approved worker types with a stage-0 positioning step, three design lanes, a shared frozen evaluation and a final audit.

The hierarchy was antibody-specialist sa-0-75c6cf37 over monoclonal-antibody-design coordinator sa-0-e3e917db, which dispatched antigen-research-scientist sa-0-b87f7a7b, antibody-tool-evidence-scout sa-1-6979e4f2, antibody-evidence-reviewer sa-0-3e4cd4e3 (dossier audit) and sa-0-f0bcca5a (final audit), antibody-workflow-scientist sa-0-7b12bb1e, and antibody-design-analyst runs sa-0-8dd88dde to sa-0-7c8a6583 (stage-0), sa-0-5310e7a3 (W1), sa-0-97944b3f (W2), sa-0-55bb29b3 (W3), sa-0-49ae4f86 to sa-0-9ac55c76 (evaluation) and sa-0-87fbc46f (report repair). The plan was stage-0 Protenix 2.0.0 positioning (3 seeds x 5 poses), 32 samples per lane, sequence and framework gates, a frozen evaluation protocol (freeze 2026-11-19T21:00:48Z before outcome inspection) with Protenix 15 poses per record and Boltz-2 cross-check, and a shortlist of 10. All execution was local with weights reused from disk; the conditional platform lane W4 was not executed.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** 720 poses zero failures; disclosed driver fixes; two audit repairs

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/logs/execution_summary.md), [run code (`research/build_dossier_json.py`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/code/research/build_dossier_json.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Stage-0 selected a pose at ipTM 0.659, the three lanes gave 82 candidates with 5 gate failures, Protenix scored 720 poses with 0 failures and Boltz-2 cross-checked 12/12 after two bounded text repairs.

Stage-0 ran local Protenix 2.0.0 for 15 poses and selected ipTM 0.659 with the epitope gate at 24/26 residues. W1 AntiBMPNN gave 32 to 21 unique with 0 framework violations; W2 IgDesign gave 32 to 29 unique with framework PASS after disclosed torch 2.6 weights_only and fp16 driver fixes and Gly/Ser-rich CDRs flagged; W3 DiffAb gave 32 to 32 unique with framework byte-identical (CA-RMSD 0.0 A). Of 82 generated, 5 failed gates (4 N-glycosylation motif, 1 new Cys), leaving 46 candidates plus H965 and D12 comparators; Protenix scored 48 records x 15 poses = 720 poses with 0 failures and Boltz-2 cross-checked 12/12. The shortlist held 10 (W1 3, W2 4, W3 3; 0 liabilities, 0 near-duplicates). The final audit passed after 2 bounded text repairs; the whole coordinator run took about 7.7 h and 26 API calls.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 33/46 above H965 evidenced; aggregates and function unestablished

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Candidates scored ipTM 0.608 to 0.801 against H965 0.6498 and D12 0.6184 with 33/46 above H965, delivered in a 10-member shortlist with a 100-row benchmark comparison.

Candidates reached Protenix ipTM 0.608 to 0.801 versus H965 0.6498 and D12 0.6184 under the identical protocol, with 33/46 exceeding H965 and 44/46 exceeding D12; epitope overlap ranged 0 to 0.923 against the 4ZQK 26-residue mask with H965 at 0.231. Deliverables were designed_sequences.fasta (82 paired VH/VL), metrics.json (1536 lines), shortlist.csv (10 ranked rows), benchmark_comparison.csv (100 rows with candidate_individual, comparator and panel_aggregate separated and H965 KD 81.6 nM only on its comparator row) and report.md with post-audit errata. No Boltzmann platform jobs were submitted. Not established: affinity or function, the W4 platform lane (not executed), the published panel AUROC, EF and AAR, and any experimental validation.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-003/reference.md)
- [Run configuration](../../../config/tasks/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08.json)
- [Workflow record](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/workflow.md)
- [Input manifest](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/logs/execution_summary.md)
- [Run code (`research/build_dossier_json.py`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/code/research/build_dossier_json.py)
- [Run code (`runs/eval/boltz2/bz_driver.sh`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/code/runs/eval/boltz2/bz_driver.sh)
- [Run code (`runs/eval/boltz2/bz_make_yaml.py`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/code/runs/eval/boltz2/bz_make_yaml.py)
- [Run code (`runs/eval/ev_protenix_driver.sh`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/code/runs/eval/ev_protenix_driver.sh)
- [Run code (`runs/eval/ev_report_build.py`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/code/runs/eval/ev_report_build.py)
- [Run code (`runs/eval/ev_report_md.py`)](../../../runs/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/code/runs/eval/ev_report_md.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/specialist_vs_reference.md)
