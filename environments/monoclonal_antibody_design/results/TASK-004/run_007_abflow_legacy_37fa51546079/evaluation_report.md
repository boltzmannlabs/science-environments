# Evaluation report — TASK-004 / run_007_abflow_legacy_37fa51546079

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_007_abflow_legacy_37fa51546079`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | Frozen EP contract and comparator; DDG naming mismatch disclosed |
| `workflow_planning` | 1 | Correct | 8.5 | Leakage gate, freeze-before-unseal, failed attempt preserved |
| `workflow_execution` | 1 | Successful | 8.0 | Fold and 32 sequences delivered; unavailable endpoints declared upfront |
| `outcome` | 1 | Accepted | 6.0 | Sequence endpoints valid; structural values later invalidated, disclosed |

## Run context

**Record 7**  Partial alternative evaluation · specialist.
**Chat-to-result support**  Partial · record 9.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Frozen EP contract and comparator; DDG naming mismatch disclosed

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [workflow record](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

An AbFlow CSP fold of a leakage-free poly-glycine-bridged 5BV7 complex followed by AntiBMPNN was expected to produce H3 candidates with measurable sequence recovery against the frozen EP1-EP9 endpoint contract.

After agcdr_diff failed (run_006) and epitope_abgen was excluded, the hypothesis of WF-C route b was that the CSP fold (checkpoint e079d3cf) of the placeholder-bridged complex, which never saw the native H3 or pose, would produce a complete 126-residue VH including the 19-token H3 window, and that AntiBMPNN on that fold would give sequences whose AAR and CAAR (12 contact positions at 6.6 A) approach the published aggregate AAR 0.4234 under the frozen EP contract. The run_id names DDG selection, but the executed route used the model score and no DDG stage was run.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Leakage gate, freeze-before-unseal, failed attempt preserved

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_007_abflow_legacy_37fa51546079.json), [workflow record](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/workflow.md), [input manifest](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/input_manifest.json), [run code (`build_gly_bridge_v6.py`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/code/build_gly_bridge_v6.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was a three-stage route: leakage gate and single CSP fold, AntiBMPNN realization on the H3 window, then freeze-before-unseal EP1-EP9 evaluation.

Stage 1 applied a pep-cache gate: the released test.pkl 5BV7 entry carries a reference-derived peptide (pep_seq and pep_struct flags true), so the run used no --pep_file, and the antigen surface from test_surf.pkl was disclosed as reference-derived antigen-side conditioning. Stage 2 ran the CSP single fold (ckpt e079d3cf, df39b478, shared GPU lock, 7.7 s) on the poly-GLY bridge complex to a complete 126-residue VH. Stage 3 ran AntiBMPNN (job 6b059ec98b9d410520f99fee after a failed icode-parse attempt 6b059dbb that was preserved) for 32 sequences in window 96-114, model antibmpnn_020. Stage 4 froze the candidate manifest (d69b49f9) before the native H3 was unsealed and evaluated EP1-EP9 under the unchanged contract, with EP6/EP7 recorded unavailable-by-construction.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Fold and 32 sequences delivered; unavailable endpoints declared upfront

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/logs/execution_summary.md), [run code (`build_gly_bridge_v6.py`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/code/build_gly_bridge_v6.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

The CSP fold completed in 7.7 s, AntiBMPNN returned 32 sequences (20 unique H3), and the frozen evaluation gave AAR mean 0.2665, CAAR 0.1667 and TM 0.109 on the shared fold.

The CSP fold produced a complete 126-residue VH including the 19-token H3 window (output 8883c0f9); AntiBMPNN attempt 6b059dbb failed on icode parsing and was preserved, and the accepted job 6b059ec98b9d410520f99fee designed 32 sequences in window 96-114 (model antibmpnn_020). EP1 AAR was mean 0.2665 and max 0.3158 (n=32, 20 unique H3), EP2 CAAR mean 0.1667 at 12 contact positions within 6.6 A, and the shared-fold structural endpoints were EP3a 54.41 A (whole-Fv refold), EP3b 41.74 A, EP3c 26.0 A, EP4 TM 0.109 and EP5 lDDT-bb 0.667. EP6 DockQ and EP7 contacts were recorded unavailable-by-construction (placeholder geometry, never zeroed), EP8 out-of-window edits were zero by construction with the whole-Fv refold disclosed, and EP9 recorded 0 identity-to-native candidates with freeze hashes.

## 4. Outcome — Accepted (`classification: 1`, `regression: 6.0/10`)

**Score justification:** Sequence endpoints valid; structural values later invalidated, disclosed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [benchmark comparison](benchmark_comparison.csv), [archived run metadata](run.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Route b delivered AAR 0.2665 (max 0.3158) and CAAR 0.1667 below the published 0.4234, with TM 0.109 on a placeholder fold that was later judged not native-like; the 32 sequences were the input to run_008's recovery.

The frozen endpoints were AAR mean 0.2665 and max 0.3158, CAAR 0.1667, EP3a 54.41 A, EP3b 41.74 A, EP3c 26.0 A, TM 0.109 and lDDT-bb 0.667, against published 60-case means of AAR 0.4234, CAAR 0.2824, TM 0.9736 and lDDT 0.8522. Structural agreement was low because the CSP fold is a whole-Fv refold of a placeholder-bridged complex, and the report makes no reproduction claim; route b is a single deterministic fold so the 32 candidates vary only in H3 sequence. The later run_008 recovery judged all 32 injected candidate folds geometrically invalid, so the shared-fold structural values remain historical negative evidence only. Not established: candidate-specific DockQ, contacts or all-atom lDDT, DDG-based selection (named but not executed), and any LCAT binding or agonism.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_007_abflow_legacy_37fa51546079.json)
- [Workflow record](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/workflow.md)
- [Input manifest](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/logs/execution_summary.md)
- [Run code (`build_gly_bridge_v6.py`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/code/build_gly_bridge_v6.py)
- [Run code (`ep3b_rmsd_complex_h3align.py`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/code/ep3b_rmsd_complex_h3align.py)
- [Run code (`evaluate_run005.py`)](../../../runs/TASK-004/run_007_abflow_legacy_37fa51546079/code/evaluate_run005.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/specialist_vs_reference.md)
