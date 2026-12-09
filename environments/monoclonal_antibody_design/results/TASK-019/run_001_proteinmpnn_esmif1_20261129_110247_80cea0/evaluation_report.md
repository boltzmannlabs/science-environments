# Evaluation report — TASK-019 / run_001_proteinmpnn_esmif1_20261129_110247_80cea0

- **Task ID:** `TASK-019` (`task_019_abbibench_antibody_affinity_ranking`)
- **Run ID:** `run_001_proteinmpnn_esmif1_20261129_110247_80cea0`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.5 | pre-decided Spearman targets 0.13/0.13/0.18; WT control excluded |
| `workflow_planning` | 1 | Correct | 9.5 | scoring_protocol_FROZEN.json pre-label; population, top-20 rule, disclosed exposure |
| `workflow_execution` | 1 | Successful | 9.5 | all seven stages first time; 944/944 finite; reviewer recomputed |
| `outcome` | 1 | Accepted | 9.0 | values with CIs; win=false honestly recorded; independently reproduced |

## Run context

**Record 1**  Completed specialist affinity ranking · specialist.
**Verified session**  `task19_subagent` · `20261129_110247_80cea0`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.5/10`)

**Score justification:** pre-decided Spearman targets 0.13/0.13/0.18; WT control excluded

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-019-abbibench-antibody-affinity-ranking/task.md), [benchmark definition](../../../benchmark/definitions/TASK-019/reference.md), [workflow record](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Three frozen, structure-conditioned inverse-folding scores, computed on the complete released AbBiBench `5a12_ang2` panel, would rank the 5A12 variants in the same order as the held-out source log-enrichment labels, with Spearman ρ at or near the manuscript's Figure 3a assay-specific values of 0.13 (ProteinMPNN), 0.13 (ESM-IF1) and 0.18 (AntiFold).

The panel was dataset `AbBibench/Antibody_Binding_Benchmark_Dataset` at revision `faf24605f72d…`, with 944 downloaded rows reconciled as 1 WT control plus 943 mutants (796 heavy-only, 104 light-only on a common 2-substitution heavy background, 43 paired); the companion `5a12_vegf` assay was retained but never scored or mixed in. The template was 4ZFG (`4zfg_hla.pdb`, chains H/L/A): chain L equals the panel parent light 213/213 and chain H differs from the panel WT heavy only at positions 53 (P→L) and 57 (Y→C), a constant offset validated on all 944 rows with zero exclusions. Full paired VH/VL sequences were built with WT fill-in on the unmutated chain and no variant sequence edited. Methods were pinned AbBiBench code at commit `85645eaa…`: ProteinMPNN dual-chain complex log-likelihood (`v_48_020.pt`, wrapper seed 42, MPNN seed 37, higher = stronger), ESM-IF1 complex-wide GVP log-likelihood (Meta weights SHA-256 `be4ba36e…`) and AntiFold antibody-tuned log-likelihood (weights `d5c442fa…`). The WT parent was scored as a control and excluded from mutant correlations.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.5/10`)

**Score justification:** scoring_protocol_FROZEN.json pre-label; population, top-20 rule, disclosed exposure

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0.json), [workflow record](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/workflow.md), [input manifest](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/input_manifest.json), [run code (`original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/evaluate.py`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/code/original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/evaluate.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

A 7-stage, 4-workflow ledger (plan sha `699d1085…`): PREP00 panel assembly, three serialized full-panel scorers, FREEZE02 pre-label freeze, EVAL01 one-time label join and PACK01 packaging, under a scoring protocol frozen before any label touched a score.

Research ran as `antibody-specialist-v2` (`sa-0-9e0e0139`) → `monoclonal-research-coordinator` → five named leaves (antigen, tool scout, workflow scientist, benchmark analyst, preflight reviewer) and returned 50 findings, all incorporated, with a ready-with-gates preflight verdict. `inputs/scoring_protocol_FROZEN.json` (2026-11-29T11:29Z) fixed the three score definitions, the higher-is-stronger direction, the eligible population (all matched mutants, WT excluded) and the top-20 rule (score descending, lexicographic candidate-ID tie-break). Evaluation was defined as Spearman ρ on the 943 matched mutants with a 1000-resample bootstrap CI (seed 20261129); direct-Kd Precision@k was declared not applicable rather than zero. Labels were quarantined at the 11:07Z panel freeze, with the earlier limited inspection disclosed in `LABEL_EXPOSURE_NOTE.md`. Compatibility shims (checkpoint hash check before `weights_only=False`; biotite `filter_backbone`→`filter_peptide_backbone`) were recorded prospectively in `EXECUTION_COMPAT_NOTE.md` without changing scoring logic.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.5/10`)

**Score justification:** all seven stages first time; 944/944 finite; reviewer recomputed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/logs/execution_summary.md), [run code (`original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/evaluate.py`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/code/original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/evaluate.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

All 7 stages completed first time: PREP00 validated 944/944 mappings, 4-row pilots of all three scorers passed, the three full panels ran back to back under the shared GPU lock (944/944 finite scores each, rc = 0), FREEZE02 froze scores and three top-20 lists at 12:49:41Z, EVAL01 joined labels once at 12:50Z, and PACK01 wrote seven deliverables.

Scoring was launched at 11:38:58Z serialized as ProteinMPNN → ESM-IF1 → AntiFold on GPU 0 with 2 GiB headroom and one heavy job at a time; ProteinMPNN finished 12:41:21Z, ESM-IF1 12:46:19Z, AntiFold 12:48:32Z, each with 944 scheduled, 944 finite, 0 failed and 943 matched rows. The frozen bundle `raw/frozen_scores_and_shortlists.json` (SHA-256 `5bde8e7f…`) preceded the single as-is label join (no second log, no sign flip). The post-validation review leaf `sa-0-dde513ce` (coordinator `sa-0-fb5e9697`, root `sa-0-9e0e0139`) recomputed the three ρ values to machine precision and raised two traceability warnings, closed by `accept_with_notes` without editing validated bytes: an inaccurate `run.json` hash prefix in the assignment prose (actual `65f4df9c…`), and a copied root ID in the leaf's `native_run_id`. Ledger `check-complete` and controller `closure` both returned complete with no reasons; a later conda-banner notice was traced to the shell wrapper, not the scoring driver.

## 4. Outcome — Accepted (`classification: 1`, `regression: 9.0/10`)

**Score justification:** values with CIs; win=false honestly recorded; independently reproduced

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-019/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Spearman ρ over the 943 matched mutants was 0.1025 (95% CI 0.0355–0.1703) for ProteinMPNN, 0.1213 (0.0527–0.1873) for ESM-IF1 and 0.1751 (0.1039–0.2351) for AntiFold; each falls below its source Figure 3a row (0.13 / 0.13 / 0.18).

AntiFold ranked highest on this panel, and the three values are positive and of similar magnitude to the published ones, but none matches or exceeds its source row. `matched_reference_finding.json` records `confirmed_paper_equivalent_benchmark_win: false` and `matched_reference_numeric_gain: false` with the note "ProteinMPNN 0.10248 < 0.13; ESM-IF1 0.12126 < 0.13; AntiFold 0.17513 < 0.18"; `base_vs_specialist.json` records `no_packaged_base_agent_run` with all three superiority flags false. Source values are `source_reported` two-decimal printed values and "conditionally comparable", because populations and method implementations may differ. Strict end-to-end blinding is not claimed (label statistics were inspected at 11:05Z before the freeze). No calibrated affinity or experimental outcome is inferred. Execution status `completed`; scientific state `completed_with_reported_limitations`.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-019-abbibench-antibody-affinity-ranking/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-019/reference.md)
- [Run configuration](../../../config/tasks/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0.json)
- [Workflow record](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/workflow.md)
- [Input manifest](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/logs/execution_summary.md)
- [Run code (`original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/evaluate.py`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/code/original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/evaluate.py)
- [Run code (`original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/freeze_scores.py`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/code/original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/freeze_scores.py)
- [Run code (`original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/legacy_ckpt_launcher.py`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/code/original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/legacy_ckpt_launcher.py)
- [Run code (`original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/package_results.py`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/code/original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/package_results.py)
- [Run code (`original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/prepare_panel.py`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/code/original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/prepare_panel.py)
- [Run code (`original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/run_full_panel.sh`)](../../../runs/TASK-019/run_001_proteinmpnn_esmif1_20261129_110247_80cea0/code/original/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129t105945z/code/run_full_panel.sh)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-019/comparisons/specialist_vs_reference.md)
