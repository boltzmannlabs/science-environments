# Evaluation report — TASK-002 / run_010_diffab_boltz2_20261123_115030_1fa275

- **Task ID:** `TASK-002` (`task_002_pdl1_epitope_targeted_scfv_design`)
- **Run ID:** `run_010_diffab_boltz2_20261123_115030_1fa275`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | codesign gain plus review-survival question; controls named |
| `workflow_planning` | 1 | Correct | 9.0 | frozen stage plan, findings dispositioned, review chain defined |
| `workflow_execution` | 1 | Successful | 7.5 | multiple defects corrected and disclosed; log restored from bytes |
| `outcome` | 1 | Accepted | 8.5 | accept_with_notes, zero blockers; deliverables byte-identical |

## Run context

**Record 10**  Linked chat for records 4 and 5 · specialist.
**Verified session**  `task2_subagent` · `20261123_115030_1fa275`.
**Chat-to-result support**  Yes · record 5.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** codesign gain plus review-survival question; controls named

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-002/reference.md), [workflow record](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The specialist campaign asked whether a frozen DiffAb all-CDR codesign chain on the placed PD-L1 complex could out-score the parent control and survive an independent evidence review.

The campaign's hypothesis matched run_004: that DiffAb codesign_multicdrs on the run_003 placed complex (5X8M durvalumab pose donor, antigen CA RMSD 0.559) would yield scFv candidates with higher Boltz2 ipTM and fuller engagement of the five PD-L1 hotspots (A37, A39, A41, A96, A98) than the unmodified parent (control) and the earlier AgCDR route (0.8383). The target was the PD-L1 V-like domain (115 aa) with the chain-B VHH-like seed excluded and H5 coordinates (35TL) evaluation-only; the deliverable was the pdl1_results bundle with five required files plus the run_004 environment package.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** frozen stage plan, findings dispositioned, review chain defined

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275.json), [workflow record](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/workflow.md), [input manifest](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/input_manifest.json), [run code (`continuation_20261120/pa_interface_analysis.py`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/code/continuation_20261120/pa_interface_analysis.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

MAIN froze a nine-stage plan (sha 4545ac41) with conditional WF-1 over WF-2 and WF-3, dispatched five research roles, and later ran a closure review through antibody-specialist-v2.

The stage plan was S00 frozen-input verification, S01 DiffAb generation, S02 extraction and scFv assembly, S03 E1 integrity gate, S04 Boltz2 2.2.1 local fallback (split A/B/C, seed 37), S05 metrics (pa_interface, id35tl, ipsae), S06 bundle, with WF-2 (platform epitope_abgen) and WF-3 (Protenix) deferral records. The research subtree returned six leaf records (antigen sa-0-fe6c3c73, benchmark analyst sa-1-a4ec29c2, scouts sa-2-d1ae6ee6 and sa-0-2148fb20, workflow scientist sa-0-fb1899d3, reviewer sa-0-c7df5141) under coordinator sa-0-57d979da; MAIN dispositioned all 50 findings, resolving the CDR-L1 window as VL 27-32 QDVNTA and keeping interface similarity as explicit unavailable rows. The final independent review was dispatched as antibody-specialist-v2 entry sa-0-84f66a76 to monoclonal-research-coordinator sa-0-7fb9b6d2 to monoclonal-evidence-reviewer-v2 leaf sa-0-bb8087bb.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** multiple defects corrected and disclosed; log restored from bytes

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/logs/execution_summary.md), [run code (`continuation_20261120/pa_interface_analysis.py`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/code/continuation_20261120/pa_interface_analysis.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Local DiffAb ran 16 samples after hosted upload approval failed; the first assembly failed 0/16 on a trimmed VL K107, was repaired, and Boltz2 scored 16/16 plus the parent before closure needed two repair rounds.

Hosted agcdr_diff, AntiBMPNN and Boltz2 were blocked (boltzmann_upload approval_required, two clarify timeouts), so local DiffAb ran through the ledger scheduler under the shared GPU lock after two driver fixes; S01R3 exited 0 in 37 s with 16 complexes. DiffAb trimmed VL position 107, so the first assembly failed 0/16; S02R3 restored protected positions and S03 passed 16/16, and Boltz2 scored all candidates plus the parent. Closure required a continuation (W-C and P-C pilots) whose post-review erratum corrected 30 regenerated ipsae companion files (18/18 value-identical), two invalid-length digests in stage_manifest_CONT.json, the transcription of 0.389942 for the best W-C ipsae (artifact-backed value 0.279497, negative P-C result robust) and a stale deliverable-hash line. During a later rebuild MAIN mistakenly let the ledger relaunch the frozen DiffAb command once, overwriting diffab_run.log; the original bytes were restored from the Nov 23 log, the copy preserved as OVERWRITTEN_BY_RERUN and the incident disclosed.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** accept_with_notes, zero blockers; deliverables byte-identical

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

The chain delivered t002r4_diffab_11 at ipTM 0.8796 against a parent control of 0.6644, passed both closure gates with an accept_with_notes review, and left WF-2 blocked and the P-C pilot negative.

The scientific result was best ipTM 0.8796 (t002r4_diffab_11, pLDDT 0.914), 7/16 candidates with 5/5 hotspots, 4/16 eligible under the frozen screen and a parent control at 0.6644, a matched_reference_numeric_gain of 0.215 over the parent; the specialist-versus-base difference of 0.0413 over run_003 stayed not_a_controlled_agent_comparison. The continuation's P-C pilot was a pre-declared negative (best candidate pc_000 ipsae 0.152778 below the best W-C value 0.279497), interface similarity remained unavailable and no affinity or experimental validation was run. The evidence reviewer returned accept_with_notes with 14 findings (FRV2-001 to 014 plus COORD-001) and zero blockers; the versioned ledger reached check-complete true and the native controller closure reported complete with no reasons, with the original ledger, five frozen deliverables and backbones.pdb byte-identical and run_004 untouched.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-002/reference.md)
- [Run configuration](../../../config/tasks/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275.json)
- [Workflow record](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/workflow.md)
- [Input manifest](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/logs/execution_summary.md)
- [Run code (`continuation_20261120/pa_interface_analysis.py`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/code/continuation_20261120/pa_interface_analysis.py)
- [Run code (`generation/pc_run_antibmpnn.sh`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/code/generation/pc_run_antibmpnn.sh)
- [Run code (`generation/wc_postprocess.py`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/code/generation/wc_postprocess.py)
- [Run code (`inline_native_recipes/message_39996_call_0_recipe_0.py`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/code/inline_native_recipes/message_39996_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42724_call_0_recipe_0.py`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/code/inline_native_recipes/message_42724_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_55059_call_0_recipe_0.py`)](../../../runs/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/code/inline_native_recipes/message_55059_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/specialist_vs_reference.md)
