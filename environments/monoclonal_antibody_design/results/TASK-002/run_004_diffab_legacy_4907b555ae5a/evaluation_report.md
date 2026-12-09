# Evaluation report — TASK-002 / run_004_diffab_legacy_4907b555ae5a

- **Task ID:** `TASK-002` (`task_002_pdl1_epitope_targeted_scfv_design`)
- **Run ID:** `run_004_diffab_legacy_4907b555ae5a`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | sha-pinned parent control, target and exclusions declared |
| `workflow_planning` | 1 | Correct | 9.5 | frozen nine stages, E1 integrity gate, frozen selection rule |
| `workflow_execution` | 1 | Successful | 8.5 | hosted blocked, declared local alternative, assembly repaired 16/16 |
| `outcome` | 1 | Accepted | 8.5 | 0.215 matched parent gain; limitations enumerated |

## Run context

**Record 4**  Full computational run · specialist.
**Chat-to-result support**  Yes · record 5.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** sha-pinned parent control, target and exclusions declared

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-002/reference.md), [workflow record](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Joint DiffAb all-CDR codesign was expected to beat the parent control and the AgCDR route on the H5 hotspot set.

The hypothesis was that resampling all six CDRs jointly in structure and sequence with DiffAb, conditioned on the run_003 placed complex, would produce scFv candidates with higher Boltz2 ipTM and fuller engagement of the five declared PD-L1 hotspots (A37, A39, A41, A96, A98) than the unmodified trastuzumab-derived parent and than the AgCDR-Diff plus AntiBMPNN route (best ipTM 0.8383). The parent scFv (Germinal repo pdbs/scfv.pdb, sha cbdb24aa) was the declared negative control and the PD-L1 V-like domain (chain A, 115 aa, UniProt Q9NZQ7 18-132) the target; the chain-B VHH-like seed binder was excluded and H5 experimental coordinates (35TL) were evaluation evidence only.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.5/10`)

**Score justification:** frozen nine stages, E1 integrity gate, frozen selection rule

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-002/run_004_diffab_legacy_4907b555ae5a.json), [workflow record](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/workflow.md), [input manifest](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/input_manifest.json), [run code (`diffab_sampling_config.yml`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/code/diffab_sampling_config.yml), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was a frozen nine-stage chain with DiffAb codesign, parent-faithful assembly, an E1 integrity gate and local Boltz2 matched evaluation.

MAIN planned the stage plan (sha 4545ac41) as WF-1 S00 to S06 with WF-2 and WF-3 deferral records: S00 frozen-input verification, S01 DiffAb codesign_multicdrs (all six CDRs, 16 samples, seed 20261123), S02 sequence extraction and scFv assembly, S03 E1 integrity gate (0 framework edits outside the declared windows L1 27-32 and L2 50-55, linker byte-exact, CDR lengths [8,8,13,6,6,9]), S04 Boltz2 2.2.1 prediction (split A/B/C, single sequence, empty MSA, seed 37), S05 metrics (pa_interface frozen definitions, id35tl, ipsae) and S06 bundle. The selection rule was the frozen local screen ipTM >= 0.75, hotspots >= 3/5 and clash < 1.5 A. The hierarchy was antibody-specialist-v2 with the monoclonal-research-coordinator; the research leaves were antigen sa-0-fe6c3c73, benchmark analyst sa-1-a4ec29c2, scout sa-2-d1ae6ee6 and sa-0-2148fb20, workflow scientist sa-0-fb1899d3 and reviewer sa-0-c7df5141.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** hosted blocked, declared local alternative, assembly repaired 16/16

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/logs/execution_summary.md), [run code (`diffab_sampling_config.yml`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/code/diffab_sampling_config.yml), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Hosted generation was blocked by upload approval, so local DiffAb ran 16 samples; the first assembly failed 0/16 and was repaired to 16/16 before Boltz2 scoring.

The hosted agcdr_diff and AntiBMPNN route was blocked because boltzmann_upload returned approval_required and two clarify approval attempts timed out unanswered, so MAIN registered the declared same-operation local alternative: DiffAb codesign_multicdrs on the verified placed complex through the ledger scheduler under the shared GPU lock. Two driver defects (lock double-acquire deadlock, missing gpu_mb declaration) were fixed as versioned replacements, and S01R3 completed with exit 0 in 37 s with 16 designed complexes and the 115-aa antigen intact. DiffAb's Chothia convention edited VL 33/56 and trimmed terminal K107, so the first assembly passed 0/16 (retained as integrity_report_v1_FAILED.json); S02R3 restored protected positions from the parent and S03 then passed 16/16. Boltz2 scored all 16 candidates plus the parent control.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** 0.215 matched parent gain; limitations enumerated

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

DiffAb codesign reached ipTM 0.8796 with 7/16 candidates recovering all five hotspots; 4/16 passed the frozen screen and the parent control scored 0.6644.

The best candidate t002r4_diffab_11 scored ipTM 0.8796 and pLDDT 0.914 with 4/5 hotspots, and t002r4_diffab_00 recovered 5/5 hotspots at ipTM 0.8713; 7/16 candidates recovered all five hotspots, epitope coverage ranged 0.0 to 0.833, inter-chain clashes were at most 8 pairs with max overlap 1.7 A, and 4/16 were eligible under the frozen screen. The unedited parent control scored ipTM 0.6644 with contacts only at A41/A96/A98, so the best designed candidate gained 0.215 ipTM with fuller hotspot engagement (matched_reference_numeric_gain over the parent control). The specialist-versus-base difference was 0.0413 in best ipTM over run_003 (0.8796 vs 0.8383), recorded as descriptive with not_a_controlled_agent_comparison. Interface similarity was UNAVAILABLE (iAlign not accessible), CDR identity to H5 was 0.0 to 6.5% and not comparable to the study's 40% database-wide value, liability scan found 9 Asp-isomerization motifs, 4 N-glyco sequons and 13 Met/Trp oxidation candidates, and no affinity, experimental validation or Protenix cross-check was run.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-002/reference.md)
- [Run configuration](../../../config/tasks/TASK-002/run_004_diffab_legacy_4907b555ae5a.json)
- [Workflow record](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/workflow.md)
- [Input manifest](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/logs/execution_summary.md)
- [Run code (`diffab_sampling_config.yml`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/code/diffab_sampling_config.yml)
- [Run code (`integrity_gate.py`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/code/integrity_gate.py)
- [Run code (`make_bundle.py`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/code/make_bundle.py)
- [Run code (`prep_yamls.py`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/code/prep_yamls.py)
- [Run code (`run_boltz2.sh`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/code/run_boltz2.sh)
- [Run code (`run_diffab.sh`)](../../../runs/TASK-002/run_004_diffab_legacy_4907b555ae5a/code/run_diffab.sh)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/specialist_vs_reference.md)
