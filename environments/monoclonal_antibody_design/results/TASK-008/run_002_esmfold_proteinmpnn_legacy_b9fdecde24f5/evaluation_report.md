# Evaluation report — TASK-008 / run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5

- **Task ID:** `TASK-008` (`task_008_egfr_scfv_design`)
- **Run ID:** `run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | own-backbone NLL gain question; reference scored identically |
| `workflow_planning` | 1 | Correct | 8.5 | same seven entities, per-entity logs, metrics table planned |
| `workflow_execution` | 1 | Successful | 8.0 | 7/7 both tools; scratch run exited 1, superseded |
| `outcome` | 1 | Accepted | 7.5 | NLL gain evidenced; discordance unresolved, single run |

## Run context

**Record 2**  ESMFold folding and ProteinMPNN score_only (v_48_020) on the same seven scFv sequences, giving own-backbone NLL 1.4510 for s18 against reference 1.4692 · normal agent.
**Chat-to-result support**  Yes · record 4.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** own-backbone NLL gain question; reference scored identically

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-008-egfr-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-008/reference.md), [workflow record](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

The same six AntiBMPNN candidates, folded by ESMFold and scored by ProteinMPNN on their own backbones, would show whether CDR-only edits improve sequence–backbone consistency relative to the cetuximab reference.

The follow-up asked a different question from the interface screen: whether the designs are more compatible with their own predicted fold than the reference is with its fold. The control was the reference scFv folded and scored under identical settings. The expected change was a lower ProteinMPNN NLL (nats, lower is better) for at least one candidate, with ESMFold mean pLDDT as the fold-stability check.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** same seven entities, per-entity logs, metrics table planned

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5.json), [workflow record](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/workflow.md), [input manifest](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/input_manifest.json), [run code (`_mpnn_score_impl.py`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/code/_mpnn_score_impl.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

ESMFold (esm-fold CLI) on reference plus six candidates, ProteinMPNN score_only with the v_48_020 weights through the her2_design runner on each candidate's own ESMFold backbone, then per-entity assembly with CDR recovery, pI and MW.

The agent planned the sequence-compatibility lane with the same seven entities as the Boltz2 lane so the two endpoints could be compared candidate by candidate. ESMFold was to produce the backbone for each sequence; ProteinMPNN --score_only 1 was to return the NLL on that backbone. The metrics table was to carry ESMFold mean pLDDT, mpnn_score_own_backbone, full and CDR recovery versus reference, mutation count, pI and MW, with per-entity logs under tool_logs/mpnn_*.log.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 7/7 both tools; scratch run exited 1, superseded

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/logs/execution_summary.md), [run code (`_mpnn_score_impl.py`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/code/_mpnn_score_impl.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

ESMFold returned 7/7 structures with reference mean pLDDT 85.4 and candidates 85.07–85.84; ProteinMPNN score_only on 7/7 npz gave reference NLL 1.4692 and best s18 1.4510; sequence recovery 0.921–0.942; an earlier scratch ESMFold of 24 candidates exited 1 and was superseded.

The ESMFold run covered reference and the six shortlisted candidates (pLDDT 85.40 reference; 85.84 s02, 85.07 s06, 85.33 s08, 85.58 s14, 85.59 s15). ProteinMPNN v_48_020 scored all seven own-backbone npz files: reference 1.4692, s18 1.4510 (best), s02 1.4718, s06 1.5384, s08 1.5123, s14 1.5124, s15 1.5138. Full recovery versus reference was 0.9212–0.9419 and CDR recovery 0.62–0.72; mutations 14–19. A scratch ESMFold of 24 candidates had exited 1 and was superseded by the seven-entity run.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** NLL gain evidenced; discordance unresolved, single run

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Best own-backbone NLL was s18 at 1.4510 versus reference 1.4692 (a sequence-compatibility gain), while ESMFold pLDDT changed little (85.84 best versus 85.4); the interface result in record 1 stayed negative.

benchmark_comparison.csv records esmfold_mean_plddt 85.4 reference against 85.84 (s02), mpnn_score_own_backbone 1.4692 reference against 1.451 (s18), and the experimental Kd as not measured. The two endpoints disagree: sequence compatibility improved slightly while predicted complex confidence fell. The discordance is reported as a property of the panel, not resolved. The NLL difference of 0.018 is small and comes from one scoring run without repeats.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-008-egfr-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-008/reference.md)
- [Run configuration](../../../config/tasks/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5.json)
- [Workflow record](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/workflow.md)
- [Input manifest](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/logs/execution_summary.md)
- [Run code (`_mpnn_score_impl.py`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/code/_mpnn_score_impl.py)
- [Run code (`assemble_metrics.py`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/code/assemble_metrics.py)
- [Run code (`esmfold_eval.py`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/code/esmfold_eval.py)
- [Run code (`mpnn_score.sh`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/code/mpnn_score.sh)
- [Run code (`plot_completed.py`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/code/plot_completed.py)
- [Run code (`prep_eval_set.py`)](../../../runs/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/code/prep_eval_set.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-008/comparisons/specialist_vs_reference.md)
