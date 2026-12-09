# Evaluation report — TASK-004 / run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 5.0 | Design-level route only; no tested hypothesis, record admits |
| `workflow_planning` | 0 | Incorrect | 5.0 | No workflow.md; config carries only identity fields |
| `workflow_execution` | 0 | Unsuccessful | 4.5 | Jobs failed or never polled; original scientific output artifacts were not retained (archival result package added in this PR) |
| `outcome` | 0 | Rejected | 2.0 | No standalone result exists; endpoints unverifiable |

## Run context

**Record 5**  Run record with missing results · normal agent.
**Chat-to-result support**  Unverified.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 5.0/10`)

**Score justification:** Design-level route only; no tested hypothesis, record admits

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [result package report](REPORT.md). Limitations: no `workflow.md` retained; no execution logs retained; hypothesis evidence is limited to archived configuration/code/report metadata.

The run attempted an epitope_abgen-then-AntiBMPNN route to fill the 5BV7 H3 gap, but the original run archive held only preparation code and no scientific output artifacts, so no tested hypothesis can be verified.

The run's design was a placeholder-bridge approach: build a glycine-bridged complex with the 19-residue H3 gap (build_gly_bridge.py through v6), run the Boltzmann epitope_abgen service, realize sequences with AntiBMPNN, and evaluate with evaluate_run005.py and an EP3b complex/H3-aligned RMSD script. The later specialist continuation recorded two epitope_abgen jobs under this route (6b044b2f8e07760a3d1b018f failed, 6b053046e20bc548f6f4fe16 accepted/unknown and never resubmitted) before the user excluded epitope_abgen on 2026-11-24. The repository run record is status partial with result_package_available false, so the hypothesis stays at the design level.

## 2. Workflow planning — Incorrect (`classification: 0`, `regression: 5.0/10`)

**Score justification:** No workflow.md; config carries only identity fields

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6.json), [input manifest](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/input_manifest.json), [run code (`build_gly_bridge.py`)](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/code/build_gly_bridge.py). Limitations: no `workflow.md` retained.

The planned workflow was a six-version gly-bridge builder feeding epitope_abgen, AntiBMPNN realization and an evaluate_run005.py endpoint script.

The retained code shows the intended stages: build_gly_bridge.py and versions v2 to v6 (8.7 to 14.6 KB) constructed the placeholder-bridged complex, evaluate_run005.py (13 KB) was to compute the endpoints, and ep3b_rmsd_complex_h3align.py computed the complex-aligned H3 RMSD used as EP3b. The inputs folder holds saved_artifacts.csv with SHA-256 hashes for every script, a run_files.csv inventory and pre-canonical and pre-split config snapshots. No workflow.md was written for this run, and the config carries only the identity fields and a time budget of about 240 minutes.

## 3. Workflow execution — Unsuccessful (`classification: 0`, `regression: 4.5/10`)

**Score justification:** Jobs failed or never polled; original scientific output artifacts were not retained (archival result package added in this PR)

**Evidence & limitations:** Cited: [provenance record](provenance.json), [run code (`build_gly_bridge.py`)](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/code/build_gly_bridge.py), [result package report](REPORT.md). Limitations: no execution logs retained in `runs/.../logs/`; underlying run `execution_status` is `partial` in `provenance.json`.

Six versions of the bridge builder and two evaluation scripts were written and hashed, the two epitope_abgen jobs ended failed and accepted/unknown, and the user excluded the tool before any result package was produced.

The saved_artifacts.csv lists 12 hashed files (build_gly_bridge.py and v2-v6, ep3b_rmsd_complex_h3align.py, evaluate_run005.py, input_manifest.json and the execution-record inventories), and the later specialist report records the epitope_abgen jobs 6b044b2f8e07760a3d1b018f (failed) and 6b053046e20bc548f6f4fe16 (accepted/unknown, never resubmitted or polled). The run.json records status partial, source_package_available true and result_package_available false with the failure reason 'Partial historical archive'; no original scientific output artifacts were retained for this run (this PR adds the archival result package containing `REPORT.md`, `provenance.json`, `evaluation.json`, and `evaluation_report.md`). The bridge-builder approach was carried forward into the run_007 CSP route, which folded the leakage-free poly-GLY bridge complex and realized 32 sequences with AntiBMPNN.

## 4. Outcome — Rejected (`classification: 0`, `regression: 2.0/10`)

**Score justification:** No standalone result exists; endpoints unverifiable

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

No standalone result exists: the run folder holds preparation code and job records only, so AAR, RMSD, TM, lDDT and DockQ are unverifiable for this route.

The repository record is partial with no retained scientific output artifacts (`candidates.csv`, `shortlist.csv`, `metrics.csv`, or `scientific_report.md`), and the epitope_abgen tool was excluded by the user on 2026-11-24 after one failed and one accepted/unknown job; chat-to-result support is unverified. The gly-bridge preparation code was reused by run_007, whose CSP fold plus AntiBMPNN realization on the same bridge produced AAR 0.2665 and structural endpoints that were later judged invalid in run_008. Not established: any epitope_abgen-generated H3, any endpoint value for this run, and whether the accepted/unknown job produced usable output (it was never polled).

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6.json)
- [Input manifest](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/input_manifest.json)
- [Run code (`build_gly_bridge.py`)](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/code/build_gly_bridge.py)
- [Run code (`build_gly_bridge_v2.py`)](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/code/build_gly_bridge_v2.py)
- [Run code (`build_gly_bridge_v3.py`)](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/code/build_gly_bridge_v3.py)
- [Run code (`build_gly_bridge_v4.py`)](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/code/build_gly_bridge_v4.py)
- [Run code (`build_gly_bridge_v5.py`)](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/code/build_gly_bridge_v5.py)
- [Run code (`build_gly_bridge_v6.py`)](../../../runs/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6/code/build_gly_bridge_v6.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/specialist_vs_reference.md)
