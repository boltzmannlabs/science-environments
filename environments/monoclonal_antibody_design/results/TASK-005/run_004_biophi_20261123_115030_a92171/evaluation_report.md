# Evaluation report — TASK-005 / run_004_biophi_20261123_115030_a92171

- **Task ID:** `TASK-005` (`task_005_gal3bp_glycan_aware_interface_refinement`)
- **Run ID:** `run_004_biophi_20261123_115030_a92171`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | matched OASis-gain question; recovery scope explicitly bounded |
| `workflow_planning` | 1 | Correct | 8.0 | full deliverable inventory with explicit status flags and hashes |
| `workflow_execution` | 1 | Successful | 8.5 | copied without rerun; reviewer verified 14 artifacts, no blockers |
| `outcome` | 1 | Accepted | 7.5 | OASis gain 0.291 to 0.487 evidenced; comparabilities relabelled |

## Run context

**Record 4**  Authoritative specialist package · specialist.
**Verified session**  `task5_subagent` · `20261123_115030_a92171`.
**Chat-to-result support**  Yes · record 7.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** matched OASis-gain question; recovery scope explicitly bounded

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md), [benchmark definition](../../../benchmark/definitions/TASK-005/reference.md), [workflow record](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

The package archived the specialist benchmark-recovery execution (ledger benchmark_recovery_20261126T050919Z) and asked whether the recovered OASis humanness endpoint represented a matched reference gain and whether the paper comparability labels were correct.

The package is the repository run record for the existing task5_subagent execution in native session 20261123_115030_a92171, whose recovery scope was BM05-01/02 (humanness endpoint on the frozen 7-arm panel) and BM05-03/04 (comparability label repairs) with no E2 scope creep, no MD/SASA/generation rerun and Mut1 never regenerated or ranked. Its scientific question was whether a fresh paired-chain BioPhi OASis measurement on the frozen panel gives a candidate above CTRL-REF, and whether the paper's Mut1 salt bridge and MD/glycan quantities can be compared. Packaging did not submit or rerun any scientific job; base runs were run_001 and run_002.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** full deliverable inventory with explicit status flags and hashes

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-005/run_004_biophi_20261123_115030_a92171.json), [workflow record](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/workflow.md), [input manifest](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/input_manifest.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/logs/agent_scientist_log.md). Limitations: no `runs/.../code/` scripts retained.

The packaging workflow assembled the recovery deliverables and added base-versus-specialist, matched-reference and comparability records with explicit status flags.

The package assembled REPORT.md, scientific_report.md (with the original report retained under raw/original_report.md), candidates.csv (saved selected/evaluated panel only), shortlist.csv, sequences.fasta, metrics.csv, benchmark_comparison.csv, humanness_panel.csv, oasis_humanness.xlsx, oasis_receipt.json, comparability_labels.json, paper_comparison.json, mut1_geometry_blocker.json, md_glycan_protocol_blocker.json, coordinate_acquisition.json, result_review and result_review_final, review manifests, recovery_report.json, verification.json, raw/ and provenance. base_vs_specialist.json recorded run_001 and run_002 as base runs with use_subagent false and config SHA-256 values, and matched_reference_finding.json recorded report_sha256 4d1d1051, reference_sha256 76e0822d, confirmed_paper_equivalent_benchmark_win false and matched_reference_numeric_gain true.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** copied without rerun; reviewer verified 14 artifacts, no blockers

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/logs/execution_summary.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Packaging copied the recovery outputs without rerunning OASis, MD, SASA or generation, preserving the original status completed_with_reported_limitations and the final reviewer verdict.

run.json records status completed_with_reported_limitations with lineage original_run_id benchmark_recovery_20261126T050919Z under MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent, relationship 'New repository run record for existing specialist execution; packaging did not submit or rerun scientific jobs', reused_results false and base_run_ids run_001 and run_002. The packaged OASis result was BioPhi OASis 1.0.11, kabat/kabat, 10% threshold, 14 chain records over 7 arms, DB gzip md5 28fa1813 reverified, XLSX sha256 201476e6. result_review_final.json records monoclonal-evidence-reviewer-v2 run sa-0-80ce0e15 (parent sa-0-3084dba3), phase result_review, status completed, 8 findings over 15 artifacts with 0 blockers, next_action accept_with_notes with unresolved_required none after independently verifying all 14 frozen artifacts plus manifest (sha b059caa1) and all 5 native returns; three provenance warnings (EVREV-T005-05 run_003 lineage label, -06 stale plan hash, -07 outside-root preservation hashes) were left for MAIN to disposition.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** OASis gain 0.291 to 0.487 evidenced; comparabilities relabelled

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The package established a matched humanness gain of OASis conservative min chain percentile 0.2906 to 0.4869 for G3BP-F1-15 over CTRL-REF, confirmed_paper_equivalent_benchmark_win false, and relabelled the paper MD/glycan and Mut1 bridge comparisons not_comparable.

The matched reference finding recorded OASis conservative min chain percentile 0.2905614035087721 for CTRL-REF against 0.4868596491228068 for G3BP-F1-15 (unit 0-1, higher preferred) as a matched antibody/control comparison and humanness descriptor only; the campaign's full panel was CTRL-REF 0.291, CTRL-MUT1 0.329, F1-02 0.386, F1-15 0.487, F1-33 0.449, F1-34 0.408 and F1-37 0.433. BM05-03 (paper L58D-Lys187 bridge at 50% GaMD occupancy versus local A58(D)-C169(K) at 44.89 A, nearest Lys NZ 19.6 A, no deposited study coordinates) was labelled not_comparable and BM05-04 (local GBn2 300 K short MD versus heated hMD 310-390 K; Man5GlcNAc2 proxy versus GlycoSHIELD poly-LacNAc) not_comparable_to_paper, with paper values (161/165 unique interactions, 67% H-bond share, E1 dSASA 2.9, global 1299 A2) kept source_reported_only. Older base runs did not measure OASis, so no base-run humanness delta exists, and no controlled agent comparison was recorded. Not established: experimental immunogenicity, exact paper-Mut1 reproduction (coordinates NOT_ACQUIRED), and any change to the E1 interface metrics.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-005/reference.md)
- [Run configuration](../../../config/tasks/TASK-005/run_004_biophi_20261123_115030_a92171.json)
- [Workflow record](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/workflow.md)
- [Input manifest](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-005/run_004_biophi_20261123_115030_a92171/logs/execution_summary.md)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/specialist_vs_reference.md)
