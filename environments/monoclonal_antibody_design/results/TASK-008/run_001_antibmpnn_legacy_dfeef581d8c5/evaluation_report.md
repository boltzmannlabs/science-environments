# Evaluation report — TASK-008 / run_001_antibmpnn_legacy_dfeef581d8c5

- **Task ID:** `TASK-008` (`task_008_egfr_scfv_design`)
- **Run ID:** `run_001_antibmpnn_legacy_dfeef581d8c5`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | raise ipTM above 0.9065 reference; matched control defined |
| `workflow_planning` | 1 | Correct | 8.5 | CDR gates, matched seven-job evaluation, benchmark planned |
| `workflow_execution` | 1 | Successful | 8.0 | 20 CDR-only unique designs; seven Boltz2 jobs completed |
| `outcome` | 1 | Accepted | 8.0 | measured negative evidenced; best s15 delta -0.052 |

## Run context

**Record 1**  AntiBMPNN CDR-only cetuximab scFv redesign (20 samples, 6 shortlisted) evaluated by Boltz2 against the 613-residue EGFR construct with the reference ipTM 0.9065 as matched control · normal agent.
**Chat-to-result support**  Yes · record 4.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** raise ipTM above 0.9065 reference; matched control defined

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-008-egfr-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-008/reference.md), [workflow record](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

CDR-only substitutions on the cetuximab scFv (vast-bear-marble, 1YY9 frame) would keep the fold stable while raising Boltz2 interface confidence against the EGFR extracellular construct above the 0.9065 reference.

The normal agent took the unmodified cetuximab scFv as control and the experimental 6.6 nM Kd (ProteinBase vast-bear-marble) as external context. Editable positions were Chothia CDRs VH 26–32, 52–56, 98–108 and VL 24–34, 50–56, 89–97, with framework, linker, pairing and disulfides protected. The expected change was a CDR-only sequence change that improves predicted interface confidence; the test was a matched Boltz2 prediction of candidate and reference against the same 613-residue EGFR construct.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** CDR gates, matched seven-job evaluation, benchmark planned

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5.json), [workflow record](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/workflow.md), [input manifest](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/input_manifest.json), [run code (`anarci_cdr.py`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/code/anarci_cdr.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN CDR-restricted generation on the Boltzmann platform, sequence gates (CDR-only, uniqueness), Boltz2 matched evaluation of shortlisted candidates and reference, ESMFold/ProteinMPNN follow-up, then benchmark comparison against the published catalog.

The agent planned three routes in parallel: AntiBMPNN CDR-restricted redesign (Boltzmann lane), agcdr_diff backbone regeneration and epitope_abgen epitope-conditioned design, each with a same-method local alternative. The AntiBMPNN route specified a CDR-only mask, 20 generated sequences, a screen for CDR-only substitutions and uniqueness, and Boltz2 complex predictions for the top six candidates plus reference under matched settings. ESMFold folding and ProteinMPNN score_only on own backbones were planned as the sequence-compatibility endpoint, and benchmark_comparison.csv was to record ipTM, confidence and CDR recovery against the reference.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 20 CDR-only unique designs; seven Boltz2 jobs completed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/logs/execution_summary.md), [run code (`anarci_cdr.py`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/code/anarci_cdr.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN job 6afafc87239a6b9f38bf3f9f returned 20 sequences, all 20 CDR-only with framework 100% preserved and 20/20 unique; six were shortlisted by ascending antibmpnn_score; 7 Boltz2 jobs (reference plus six candidates) completed with reference ipTM 0.9065 and best candidate s15 0.8549.

The AntiBMPNN submission (doc 6afafc87239a6b9f38bf3f9f, generation_count 20, CDR-only mask, allow_partial_validation) returned 20 designs that passed the CDR-only and uniqueness gates. The shortlist took the six lowest antibmpnn_score candidates: s02, s06, s08, s14, s15, s18. Seven Boltz2 jobs (one reference, six candidates) completed; the reference scored ipTM 0.9065, confidence 0.9154, complex pLDDT 0.9176, and the best candidate s15 scored ipTM 0.8549 (delta -0.052), confidence 0.9008, complex pLDDT 0.9122. Candidate ipTM spanned 0.6115 (s02) to 0.8549 (s15). The agcdr_diff lane produced two VOID outputs and the epitope_abgen lane stayed pending, so neither entered this record.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** measured negative evidenced; best s15 delta -0.052

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

No candidate exceeded the reference ipTM 0.9065; the best was s15 at 0.8549 (delta -0.052, 14 CDR mutations, CDR recovery 0.72), so the matched interface result is a measured negative.

metrics.csv holds six candidate rows plus reference; benchmark_comparison.csv lists reference ipTM 0.9065 against best candidate 0.8549, confidence 0.9154 against 0.9008, CDR recovery 1.0 against 0.72, framework preserved yes on both, and the experimental Kd 6.6e-9 M as not reproducible by prediction. The shortlist ranks s15 first by ipTM. No experimental affinity or EGFR inhibition was measured, and the published catalog values are external context only. This run is the accepted structure screen whose predictions record 2 and record 3 reuse.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-008-egfr-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-008/reference.md)
- [Run configuration](../../../config/tasks/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5.json)
- [Workflow record](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/workflow.md)
- [Input manifest](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/logs/execution_summary.md)
- [Run code (`anarci_cdr.py`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/code/anarci_cdr.py)
- [Run code (`collect_metrics.py`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/code/collect_metrics.py)
- [Run code (`fetch_all.py`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/code/fetch_all.py)
- [Run code (`fetch_results.py`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/code/fetch_results.py)
- [Run code (`make_boltz2_payloads.py`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/code/make_boltz2_payloads.py)
- [Run code (`parse_screen.py`)](../../../runs/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/code/parse_screen.py)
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
