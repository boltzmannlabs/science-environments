# Evaluation report — TASK-005 / run_003_antibmpnn_20261123_115030_a92171

- **Task ID:** `TASK-005` (`task_005_gal3bp_glycan_aware_interface_refinement`)
- **Run ID:** `run_003_antibmpnn_20261123_115030_a92171`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | CTRL-REF/CTRL-MUT1 controls; candidate selection fixed pre-output |
| `workflow_planning` | 1 | Correct | 9.0 | frozen sha-pinned 17-stage ledger with independent review |
| `workflow_execution` | 1 | Successful | 8.0 | completed after voided submission; H-bond/Prodigy fixes mid-run |
| `outcome` | 1 | Accepted | 7.0 | G3BP-F1-34 supported; Prodigy unimproved, humanness not covered |

## Run context

**Record 3**  Specialist matched evaluation · specialist.
**Chat-to-result support**  Yes · record 4.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** CTRL-REF/CTRL-MUT1 controls; candidate selection fixed pre-output

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md), [benchmark definition](../../../benchmark/definitions/TASK-005/reference.md), [workflow record](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN CDR-only redesign, evaluated on a paper-exact E1 spine with a published Mut1 control, was expected to produce candidates that match the reference interface and improve stability or Prodigy energy.

The hypothesis of WF-A was that a 40-candidate AntiBMPNN fixed-backbone CDR-only library (masks A 26-34, 52-59, 98-112; B 27-32, 50-52, 89-97; 0 framework edits), when five candidates are evaluated on a matched paper-exact-E1 spine alongside CTRL-REF (WT) and CTRL-MUT1 (published L58D/Y91D control, never ranked), would show E1 engagement and MD stability comparable to or better than the controls. E1 paper-exact was frozen as mature T202, F209, D236, S238, F239, M241, P242, Y246 and Q274-V281 (full-length 220-299, 16/16 verified on chain C) with full-length numbering equal to mature plus 18; selection of the five candidates was fixed before any predictor output.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** frozen sha-pinned 17-stage ledger with independent review

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-005/run_003_antibmpnn_20261123_115030_a92171.json), [workflow record](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/workflow.md), [input manifest](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/input_manifest.json), [run code (`s01_adopt_library.py`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/code/s01_adopt_library.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was a 17-stage, 23-endpoint ledger: reuse the AntiBMPNN library by scientific identity, build seven full-side-chain arms, run a fresh positive control, then matched interface chemistry, glycan proxy, Prodigy, sequence quality, MD, MolProbity and benchmark comparison under independent review.

The plan (sha a79c8cf9) ran p0-intake, ga-reuse-library, p0-glycan-v2, e-build-arms-v2, e-s1-control-v4, e-tc01 to e-tc05, e-tc10, seqq, netsolp, stabddg, e-md-shortlist-gate, e-tc04-md-v2, e-md-analysis and e-benchmark-csv-v3. Arms were built by graft, PDBFixer and GBn2 minimization; the glycan proxy was a Man5GlcNAc2 conformer set (24 conformers, 6 sites x 4) on the mature reference; de novo AFM used 5 models per arm with the full 567-residue antigen; MD was 3 seeds x (0.5 + 1.0 ns) GBn2 per arm. The research ran through antibody-specialist-v2 with five approved workers (about 2 h 13 min, 65 findings dispositioned, 64 incorporated and 1 inapplicable), MAIN consolidated because the entry's read scope blocked it, and the result review was monoclonal-evidence-reviewer-v2 sa-0-1e00cc79.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** completed after voided submission; H-bond/Prodigy fixes mid-run

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/logs/execution_summary.md), [run code (`s01_adopt_library.py`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/code/s01_adopt_library.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The 40-candidate library was reused without resubmission, seven arms were built with 0 framework edits, the CTRL-S1 control passed 5/5 on-interface, and 7 x 5 AFM models, 21/21 MD replicas and MolProbity on all seven arms completed after a voided hand-typed submission.

The AntiBMPNN library from terminal-Success job 6b001b888113790ff9a8b5d5 was adopted by scientific identity (identical input hash, masks and tool) with no duplicate submission. CTRL-REF, CTRL-MUT1 and G3BP-F1-02/15/33/34/37 were built with full side chains (E1 RMSD vs reference 0.40 to 0.60 A, 0 severe clashes). CTRL-S1 passed via fresh Multimer job 6b045803e20bc548f6f4f2d7 (5/5 on the E1/template interface, E1 16/16, rank-1 ipTM 0.30); one corrupted hand-typed submission 6b0456d2 was recorded VOID and never used. Interface chemistry gave 838 contacts and 6 H-bonds for CTRL-REF, 760/6 for CTRL-MUT1 and 628 to 680 for candidates with 0 salt bridges (D58 and K169 about 45 A apart). De novo AFM gave candidates ipTM 0.28 to 0.32 with only G3BP-F1-34 placing 2/5 models on-E1, while CTRL-MUT1 reached 0.72 off-E1 (flagged, never pooled). Prodigy dG was -17.2 (CTRL-REF), -17.4 (CTRL-MUT1) and -15.8 to -17.0 (candidates). MD worst-replica max iRMSD was 5.86 A (CTRL-REF), 4.83 A (CTRL-MUT1) and 3.37 to 6.95 A (candidates). MolProbity (job 6b05554a274b4c9537b25ec1) gave clashscores 0.16 to 0.99. Mid-run fixes included the H-bond definition (explicit hydrogens, backbone donors/acceptors) and a Prodigy regex repaired in stage v3; the StaB-ddG tier was dropped after a checked trial returned L58Y instead of Mut1's L58D.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** G3BP-F1-34 supported; Prodigy unimproved, humanness not covered

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

G3BP-F1-34 was the strongest candidate (MD max iRMSD 3.37 A, persistence 0.644, 2/5 on-E1 models) while Prodigy energy (candidates -15.8 to -17.0 vs CTRL-REF -17.2) did not improve and humanness stayed NOT COVERED.

The frozen results were interface contacts 628 to 680 for candidates against 838 for CTRL-REF, E1 dSASA 0.0 on every arm with global per-site occlusion sums 188 to 192 A2 and 0 glycan-antibody clashes, Prodigy dG -15.8 to -17.0 (G3BP-F1-33 most favourable) against CTRL-REF -17.2 and CTRL-MUT1 -17.4, de novo ipTM 0.28 to 0.32 with only G3BP-F1-34 on-E1, MD worst-replica iRMSD 3.37 to 6.95 A with G3BP-F1-34 best, germline IGHV1-69*02/IGKV3-15*01 at V-identity 0.82 to 0.95, and 0 unpaired Cys or deamidation or glycosylation motifs in CDRs. The independent review passed with corrections, all six applied. Not established: humanness EP-SEQ-04 (BioPhi unavailable; germline identity not substituted), the paper's L58D-K187 bridge (geometrically absent in this template pose, about 45 A), the paper's heated-hMD protocol and 2.9/~1299 A2 glycan values (not_comparable), E2 endpoints (numbering conflict), and affinity; a ledger runtime edge case left the five canonical deliverable paths unregistered though content-verified.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-005/reference.md)
- [Run configuration](../../../config/tasks/TASK-005/run_003_antibmpnn_20261123_115030_a92171.json)
- [Workflow record](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/workflow.md)
- [Input manifest](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/logs/execution_summary.md)
- [Run code (`s01_adopt_library.py`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/code/s01_adopt_library.py)
- [Run code (`s02_glycan_conformers.py`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/code/s02_glycan_conformers.py)
- [Run code (`s03_build_arms.py`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/code/s03_build_arms.py)
- [Run code (`s04_afm_analyze.py`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/code/s04_afm_analyze.py)
- [Run code (`s05_interface_chem.py`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/code/s05_interface_chem.py)
- [Run code (`s06_sasa_glycan.py`)](../../../runs/TASK-005/run_003_antibmpnn_20261123_115030_a92171/code/s06_sasa_glycan.py)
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
