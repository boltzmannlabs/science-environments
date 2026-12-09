# Evaluation report — TASK-006 / run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24

- **Task ID:** `TASK-006` (`task_006_vhh_ha_rsv_fixed_framework_design`)
- **Run ID:** `run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | HA dG favorable versus RSV crop decoy control |
| `workflow_planning` | 1 | Correct | 7.0 | proxies defined; five-criterion reference comparison planned |
| `workflow_execution` | 1 | Successful | 8.0 | all measurements with sha256 manifest; no scientist log |
| `outcome` | 1 | Accepted | 6.5 | descriptive +1.4 delta evidenced; all reference rows mismatched |

## Run context

**Record 4**  Legacy PPIFlow HA nanobody lead with Boltz-2 confidence, PRODIGY HA/RSV and exposure-filtered aggregation measurements · normal agent.
**Chat-to-result support**  Unverified.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** HA dG favorable versus RSV crop decoy control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-006-vhh-ha-rsv-fixed-framework-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-006/reference.md), [workflow record](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/workflow.md), [execution log (`audit.json`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/logs/audit.json), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

A single de novo PPIFlow nanobody (run 2, seed 1) designed against HA would show Boltz-2 structural consistency and a favorable PRODIGY HA dG relative to an RSV crop decoy.

The legacy run retained one lead sequence, ppiflow_HA_nanobody_run_2_s1, from an earlier PPIFlow sampling round and asked whether it was structurally consistent and HA-specific in silico. Its control was the RSV crop antigen: specificity was measured as PRODIGY dG(RSV crop) minus dG(HA), with a positive value expected for an HA binder. Aggregation was scored with an exposure-filtered Kyte–Doolittle mean and humanness with a whole-VHH 9-mer reference-match fraction.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 7.0/10`)

**Score justification:** proxies defined; five-criterion reference comparison planned

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24.json), [workflow record](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/workflow.md), [input manifest](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/input_manifest.json), [run code (`audit_method.py`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/code/audit_method.py), [execution log (`audit.json`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/logs/audit.json). Limitations: All primary stage artifacts are present in the repository.

PPIFlow generation, Boltz-2 VHH-self confidence (pLDDT, PAE), PRODIGY on HA and on the RSV crop, exposure-filtered aggregation and 9-mer humanness proxies, then a five-criterion comparison against the published reference.

The workflow kept the retained lead and ran Boltz-2 on the VHH alone to obtain pLDDT and PAE for the self-structure check. PRODIGY was run twice, once against HA and once against the RSV crop, and the difference was recorded as the HA-versus-decoy measure. Two proxy scripts (audit_method.py, surface_proxy_method.py, humanness_proxy_method.py) computed the exposure-filtered aggregation score and the 9-mer humanness fraction. benchmark_comparison.csv then compared each value against the published reference convention (SAP, OASis Identity, Rosetta ddG, RF2 pAE, RF2 joint RMSD).

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** all measurements with sha256 manifest; no scientist log

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`audit.json`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/logs/audit.json), [execution log (`jobs.json`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/logs/jobs.json), [run code (`audit_method.py`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/code/audit_method.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Boltz-2 returned VHH-self RMSD 1.929 Å and mean cross-chain PAE 6.895 Å; PRODIGY gave HA dG -12.2 and RSV-crop dG -10.8; the run also kept two comparison complexes (run0s4 HA -8.9, run0s4 RSV -8.6) in prodigy.csv.

The HA_confidence model files (model_0 PDB, confidence JSON, PAE, pLDDT) and the HA and RSV energy complexes are saved under results/…/run_2_s1/. PRODIGY produced -12.2 kcal/mol for the lead against HA and -10.8 against the RSV crop, a difference of +1.4 kcal/mol. prodigy.csv also holds run0s4_RSV (-8.6) and run0s4_HA (-8.9) from a prior comparison sample. The aggregation proxy returned -1.242 and the humanness proxy 0.5487. The run folder has no agent_scientist_log.md; its logs/ directory holds audit.json, jobs.json and sha256_manifest.json as the execution record.

## 4. Outcome — Accepted (`classification: 1`, `regression: 6.5/10`)

**Score justification:** descriptive +1.4 delta evidenced; all reference rows mismatched

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The lead measured PRODIGY HA dG -12.2 against RSV crop -10.8 (delta +1.4), Boltz-2 self RMSD 1.929 Å and PAE 6.895 Å; every published-reference row is marked as a different scoring definition, so no benchmark comparison was established.

benchmark_comparison.csv lists five criteria, each with comparison_scope set to a mismatch: SAP versus exposure-filtered Kyte–Doolittle, OASis versus 9-mer fraction 0.5487, Rosetta ddG versus PRODIGY -12.2, RF2 pAE fraction versus a single +1.4 kcal/mol crop difference, and RF2 RMSD/pAE versus 1.929 Å / 6.895 Å. The shortlist holds one row. This package predates the specialist campaign and shares no scoring pipeline with record 1, so the two cannot be compared numerically; it is a single-sequence descriptive measurement with no experimental affinity.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-006-vhh-ha-rsv-fixed-framework-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-006/reference.md)
- [Run configuration](../../../config/tasks/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24.json)
- [Workflow record](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/workflow.md)
- [Input manifest](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/input_manifest.json)
- [Execution log (`audit.json`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/logs/audit.json)
- [Execution log (`jobs.json`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/logs/jobs.json)
- [Execution log (`sha256_manifest.json`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/logs/sha256_manifest.json)
- [Run code (`audit_method.py`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/code/audit_method.py)
- [Run code (`humanness_proxy_method.py`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/code/humanness_proxy_method.py)
- [Run code (`surface_proxy_method.py`)](../../../runs/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/code/surface_proxy_method.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-006/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-006/comparisons/specialist_vs_reference.md)
