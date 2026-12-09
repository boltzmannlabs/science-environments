# Evaluation report — TASK-002 / run_006_rfdiffusion_boltz2_20261110_130538_d1f299

- **Task ID:** `TASK-002` (`task_002_pdl1_epitope_targeted_scfv_design`)
- **Run ID:** `run_006_rfdiffusion_boltz2_20261110_130538_d1f299`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | post-hoc hotspot recovery question; comparator values declared |
| `workflow_planning` | 1 | Correct | 8.5 | fixed chain convention and two-layer evaluation plan |
| `workflow_execution` | 1 | Successful | 8.5 | checksum-manifest verified; epitope_abgen silence disclosed |
| `outcome` | 1 | Accepted | 7.5 | 5/5 hotspots claimed; weak H5 reconstruction disclosed |

## Run context

**Record 6**  Earlier normal-agent campaign · normal agent.
**Verified session**  `task2` · `20261110_130538_d1f299`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** post-hoc hotspot recovery question; comparator values declared

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-002/reference.md), [workflow record](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The campaign tested whether RF-Antibody/rfdiffusion_proteinmpnn could generate PD-L1 binders engaging the H5 hotspot set when the epitope_abgen branch stayed silent.

The task was the Germinal PD-L1/H5 benchmark with PDB 35TL as experimental reference, hotspot set I37, Y39, E41, R96 and M98, published H5 RMSD 1.25 A, 470 passing designs and CDR identity of about 40% as the comparator values. The campaign first submitted the epitope-conditioned epitope_abgen branch, which did not return a candidate output set, so the hypothesis under test became whether RF-Antibody binders, with epitope engagement assessed post hoc from predicted structures, could recover the hotspot pattern and what the Boltz2 H5 reconstruction would score under an open-source reference protocol.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** fixed chain convention and two-layer evaluation plan

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299.json), [workflow record](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/workflow.md), [input manifest](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/input_manifest.json), [run code (`inline_native_recipes/message_10078_call_0_recipe_0.py`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/code/inline_native_recipes/message_10078_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was RF-Antibody generation, Boltz2 evaluation of ten candidates, a five-candidate shortlist and an open-source benchmark extension.

The plan was RF-Antibody/rfdiffusion_proteinmpnn generation of 20 candidates, selection of 10 for local Boltz2 complex prediction, confidence/contact/hotspot/clash analysis, post-hoc epitope engagement ranking, a five-candidate shortlist (rf1_d5, rf1_d2, rf1_d3, rf0_d5 and the rf0_d0 off-epitope contrast) and Antibody_Prediction property annotations. A second layer added Prodigy, FreeSASA, DockQ (H5 vs 35TL, chain mapping ABC:ABC), Foldseek and AbNumber/ANARCI IMGT numbering with tool reference.md files, all under the same chain convention A = PD-L1, B = VH, C = VL and heavy-atom contacts at 5.0 A.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** checksum-manifest verified; epitope_abgen silence disclosed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/logs/execution_summary.md), [run code (`inline_native_recipes/message_10078_call_0_recipe_0.py`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/code/inline_native_recipes/message_10078_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

RF-Antibody generated 20 candidates, 10 were predicted with Boltz2, and the benchmark extension passed with 5 candidate and 2 reference metric records.

The campaign generated 20 RF-Antibody candidates and evaluated 10 with sequential Boltz2 prediction; the five shortlisted were rf1_d5, rf1_d2, rf1_d3, rf0_d5 and rf0_d0. The open-source extension produced candidate_metrics.csv, reference_metrics.json, workflow.md, six tool reference.md files (prodigy, freesasa, dockq, foldseek, boltz2, abnumber) and benchmark_comparison.md under evidence/benchmark_20261111_open_source/. Verification recorded 5 candidate metric records, 2 reference metric records, 75 Foldseek result rows and 18 checksum-manifest entries verified. The epitope_abgen branch produced no output; the Boltz2 H5 reconstruction was run locally as the reference control and scored with DockQ against 35TL.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** 5/5 hotspots claimed; weak H5 reconstruction disclosed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Four shortlisted RF-Antibody candidates contacted all five hotspots with rf1_d5 at ipTM 0.772, while the Boltz2 H5 reconstruction scored 14.94 A RMSD and DockQ 0.725.

The shortlist gave rf1_d5 ipTM 0.772, ipDE 3.06, pLDDT 0.904 and 5/5 hotspot coverage; rf1_d2, rf1_d3 and rf0_d5 also covered 5/5 with ipTM 0.714, 0.680 and 0.551, and rf0_d0 reached ipTM 0.813 but 0/5 hotspots and was kept only as the off-epitope contrast. Buried surface area for the engaged candidates was 779.71 to 1014.89 A2 and Prodigy estimates ranged -10.7 to -12.5 kcal/mol, all model-derived. The Boltz2 H5 reconstruction scored 14.94 A global RMSD vs 35TL and DockQ 0.725, with 2/5 hotspot coverage versus 5/5 experimental. Not established: the epitope_abgen route (silent), iAlign interface similarity (not computed), CDR identity percent (not computed), and any affinity or experimental validation.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-002/reference.md)
- [Run configuration](../../../config/tasks/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299.json)
- [Workflow record](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/workflow.md)
- [Input manifest](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_10078_call_0_recipe_0.py`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/code/inline_native_recipes/message_10078_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10082_call_0_recipe_0.py`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/code/inline_native_recipes/message_10082_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10084_call_0_recipe_0.py`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/code/inline_native_recipes/message_10084_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10088_call_0_recipe_0.py`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/code/inline_native_recipes/message_10088_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10090_call_0_recipe_0.py`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/code/inline_native_recipes/message_10090_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10092_call_0_recipe_0.py`)](../../../runs/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/code/inline_native_recipes/message_10092_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/specialist_vs_reference.md)
