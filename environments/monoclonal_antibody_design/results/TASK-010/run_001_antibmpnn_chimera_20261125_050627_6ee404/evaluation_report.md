# Evaluation report — TASK-010 / run_001_antibmpnn_chimera_20261125_050627_6ee404

- **Task ID:** `TASK-010` (`task_010_chimera_epitope_conditioned_cdr_design`)
- **Run ID:** `run_001_antibmpnn_chimera_20261125_050627_6ee404`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | positive control must score AAR 1.0; comparator named |
| `workflow_planning` | 1 | Correct | 9.0 | K/seeds/ranking frozen before generation; DiffAb rejected for mask mismatch |
| `workflow_execution` | 1 | Successful | 9.0 | positive control reproduced; documentation blockers resolved; review accept_with_notes |
| `outcome` | 1 | Accepted | 8.0 | NO matched comparator marked; no superiority claim made |

## Run context

**Record 1**  Packaged single-case 4g6j_H_L_A reconstruction: AntiBMPNN fixed-backbone CDR-H3 design with K=16 frozen across seeds 42/123/7, model-ranked top-1 AB_123_s5 at AAR 0.4545, retrospective best-of-K 0.5455, 16/16 eligible · specialist.
**Verified session**  `task10_subagent` · `20261125_050627_6ee404`.
**Chat-to-result support**  Yes · record 4.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** positive control must score AAR 1.0; comparator named

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-010-chimera-epitope-conditioned-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-010/reference.md), [workflow record](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Masking exactly the 11-residue IMGT CDR-H3 (indices 96–106) on the 4G6J canakinumab–IL-1β complex and designing it with AntiBMPNN on the fixed native backbone would recover a sequence closer to the native ARDLRTGPFDY than a whole-split MEAN/RAAD baseline, while every other VH/VL residue stays fixed.

The control was the native complex itself: a positive-control reconstruction that must score AAR 1.0, RMSD ~0 and epitope F1 1.0 to validate the converter and evaluator. The expected change was sequence-only recovery on an inherited backbone; the hypothesis explicitly excluded independent structure-prediction evidence, since the H3 loop geometry is the deposited native one.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** K/seeds/ranking frozen before generation; DiffAb rejected for mask mismatch

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404.json), [workflow record](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/workflow.md), [input manifest](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/input_manifest.json), [run code (`original/code/ST0_verify.py`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/code/original/code/ST0_verify.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Restore the pinned task/reference/case files (hashes 2cd87a2e, 24ba0b64, 319a0452); freeze K/seeds/intrinsic ranking rule before generation; AntiBMPNN with fixed_positions_jsonl fixing every position except H3 96–106; parse 6 samples per seed (K=16 after dedup); freeze rank by generator score; score AAR/CAAR/RMSD/Fnat/DockQ/epitope F1/iRMSD/TM/CHIMERA S and B; bundle five deliverables; post-validation review through antibody-specialist-v2.

DiffAb was the planned W1 generator but its ANARCI/Chothia H_CDR3 mask (H95–102, 8 residues) could not match the pinned 11-residue IMGT edit region, so AntiBMPNN was chosen because it accepts explicit fixed_positions_jsonl. The plan froze K=16 across seeds 42, 123, 7 and the generator-intrinsic ranking rule at 2026-11-26T07:56:24Z before any evaluator scoring. Stages ran prep → generation → freeze/rank → evaluation → bundle with a ledger that required a native post-validation review after the last stage validation.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** positive control reproduced; documentation blockers resolved; review accept_with_notes

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/logs/execution_summary.md), [run code (`original/code/ST0_verify.py`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/code/original/code/ST0_verify.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN returned 18 raw designs (6+6+6 per seed), re-parsed to 16 unique candidates (6+5+5) without a model re-run; all 16 scored with zero scoring errors and 16 eligible; the positive control reproduced AAR 1.0, RMSD 2.1e-07 Å, epitope F1 1.0; the first post-validation review sa-0-e2b00fa9 returned accept_with_notes with 4 documentation blockers, resolved by computing heavy–light pairing disulfides and a CA–CA steric scan of designed H3 as a supplementary artifact.

MAIN verified that the identical Fnat 1.0/DockQ 1.0/F1 1.0 and RMSD ~0 across candidates were expected for a fixed backbone and confirmed that the designed H3 sequences actually differed from native. The ST4 bundle stage was invalidated and re-validated after the canonical five deliverables were built. The final post-validation review sa-0-0fb9595f returned accept_with_notes; 64 findings (47 recovery + 10 original research + 7 leaf review) were disposed, the original bundle stayed untouched (21880d99…), and check-complete returned complete True with no reasons.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** NO matched comparator marked; no superiority claim made

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Model-ranked top-1 AB_123_s5 (H3 ARDLRTGPFDY → AREYRGGAMDF, generator score 0.8773) scored AAR 0.4545, CAAR 0.5, epitope F1 1.0, CHIMERA S 0.85 and CHIMERA B 0.8; retrospective best-of-K AAR was 0.5455 (AB_7_s3, ARDYRGYAMDY), range 0.3636–0.5455; matched_reference_numeric_gain false and confirmed_paper_equivalent_benchmark_win false.

The published MEAN/RAAD rows are whole-split (292-case) means with undeclared best-of-K (AAR 0.37–0.42, CAAR 0.21–0.24, DockQ 0.57–0.64), so benchmark_comparison.csv marks them as NO matched comparator and no superiority claim is made. The near-zero RMSD and DockQ ~1.0 are inherited native geometry, not a prediction win. Native recovery is not experimental affinity. base_vs_specialist.json lists base_runs [] and status no_packaged_base_agent_run with controlled_harness_superiority_established false. Scientific state completed_with_reported_limitations.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-010-chimera-epitope-conditioned-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-010/reference.md)
- [Run configuration](../../../config/tasks/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404.json)
- [Workflow record](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/workflow.md)
- [Input manifest](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/logs/execution_summary.md)
- [Run code (`original/code/ST0_verify.py`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/code/original/code/ST0_verify.py)
- [Run code (`original/code/ST1_generate.py`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/code/original/code/ST1_generate.py)
- [Run code (`original/code/ST1_reparse.py`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/code/original/code/ST1_reparse.py)
- [Run code (`original/code/ST2_freeze.py`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/code/original/code/ST2_freeze.py)
- [Run code (`original/code/ST3_evaluate.py`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/code/original/code/ST3_evaluate.py)
- [Run code (`original/code/ST3b_eligibility.py`)](../../../runs/TASK-010/run_001_antibmpnn_chimera_20261125_050627_6ee404/code/original/code/ST3b_eligibility.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-010/comparisons/specialist_vs_reference.md)
