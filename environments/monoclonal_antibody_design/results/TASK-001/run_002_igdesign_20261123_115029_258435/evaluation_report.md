# Evaluation report — TASK-001 / run_002_igdesign_20261123_115029_258435

- **Task ID:** `TASK-001` (`task_001_her2_trastuzumab_interaction_optimization`)
- **Run ID:** `run_002_igdesign_20261123_115029_258435`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | fixed-geometry attribution mechanism with matched reference control |
| `workflow_planning` | 1 | Correct | 9.5 | froze selection rule, PASS gate, identical evaluation before scoring |
| `workflow_execution` | 1 | Successful | 8.5 | verified reuse, reference-first qualification, format defects repaired v2 |
| `outcome` | 1 | Accepted | 8.0 | ipTM sentence corrected; DDG, humanness, benchmark unresolved |

## Run context

**Record 2**  Same workflow as record 3 · specialist.
**Chat-to-result support**  Yes · record 3.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** fixed-geometry attribution mechanism with matched reference control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md), [benchmark definition](../../../benchmark/definitions/TASK-001/reference.md), [workflow record](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Could an alternative generator produce eligible designs with better scores than the matched reference?

The specialist started from a different idea than the normal agent. Language-model inverse folding (ESM-2 3B + igMPNN, the IgDesign decoder) conditioned on the fixed 1N8Z complex with the paired light chain and HER2 present should sample CDR sequences more compatible with the crystal paratope–epitope geometry than AntiBMPNN's per-chain sampling did. The CDR backbones and framework are unchanged by construction, so any predicted interaction change is attributable to interface sequence complementarity at fixed geometry.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.5/10`)

**Score justification:** froze selection rule, PASS gate, identical evaluation before scoring

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-001/run_002_igdesign_20261123_115029_258435.json), [workflow record](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/workflow.md), [input manifest](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/input_manifest.json), [run code (`boltz_metrics.py`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/code/boltz_metrics.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Froze the selection rule, reference check, evaluation protocol and quality gates.

The plan was written down before any scoring. Edit scope was mask (a): 47 CDR positions (VH 26–33/51–58/97–109; VL 27–32/50–52/89–97) in the `1n8z_deposited_sequential` numbering, with disulfides H22/H96/L23/L88 and every framework position protected. The run_001 mask (b) was banned because it exposed H96. All 47 positions were verified against ANARCI IMGT CDR windows. The evaluation lane was a local Boltz2 trimer [HER2, VH, VL] with empty MSA, seed 20261123, 3 recycling steps, 200 sampling steps and one diffusion sample, identical for the reference and every candidate. Selection before evaluation was by mean 6-CDR cross-entropy loss ascending with diversity caps (≤2 per HCDR3, ≤3 per LCDR3); final rank key was mean Prodigy dG ascending among gate-passers, tie-broken by mean pair ipTM. The PASS gate (recall_A ≥ 0.5, loops ≥ 2/3, clashes ≤ 3) and the unmodified reference running in the same batch were both fixed in advance.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** verified reuse, reference-first qualification, format defects repaired v2

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/logs/execution_summary.md), [run code (`boltz_metrics.py`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/code/boltz_metrics.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Reused an accepted generation output and ran a matched panel of eight candidates plus reference.

The IgDesign generation was not resubmitted. The previously accepted platform job (doc `6b00316e0d6c…`) had an input identical to the pinned copy apart from one REVDAT header line, so its 1,000 samples were reused; 990 unique pairs passed the verification suite (lengths 120/107, framework byte-identity, no new Cys, disulfides unchanged, edits inside the mask, none equal to reference) and 8 were selected by the frozen rule as T001-D-001…008. The lane was qualified reference-first: the reference trimer returned all 19 crystal epitope residues (recall_A 1.000), which validated the converter before any candidate was modelled. Two pre-model input-format failures (FASTA headers; missing MSA) were kept as evidence without any scientific compute. The first reference-lane and candidate-structure stages were blocked on these format defects and completed in v2 replacements. The platform pair lane was deliberately not used because it returns pairwise dimers only. Each of the 9 constructs then received Boltz2 confidence (trimer ipTM, per-pair chain ipTM), CDR-local pLDDT over the mask, Prodigy dG on identically extracted VH–HER2 and VL–HER2 pair PDBs, retention metrics A–D against frozen crystal sets, and heavy-atom clashes below 2.2 Å.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** ipTM sentence corrected; DDG, humanness, benchmark unresolved

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Seven passed the recorded gate. Mean predicted energy reached −9.30 versus −8.55 kcal/mol. The claimed confidence improvement for the top row required correction.

The reference scored VH/VL Prodigy dG −9.0/−8.1 (mean −8.55), mean pair ipTM 0.541, 1 clash. T001-D-008 led the frozen rank key at mean dG −9.30 (Δ −0.75) but its pair ipTM was 0.480, below the reference; the original report sentence grouping it among simultaneous ipTM wins was inconsistent with its own numeric table and was corrected. T001-D-001 was the strongest combined profile (−9.10 dG, pair ipTM 0.702, +0.161 over reference) and T001-D-004 was the only clash-free candidate. CDR pLDDT stayed within 0.08 of the reference for every candidate. T001-D-003 was excluded on 4 clashes despite passing retention. Stability-Binding DDG was not run (sign-convention control unresolved), humanness was reported unresolved, and the published Ab-SELDON REF15 REU endpoints stayed non-comparable (Rosetta REU on a 122-aa reduced construct versus Prodigy kcal/mol on full-ECD Boltz2 trimers). Pose RMSD was a disclosed confound (12–77 Å), so retention was gated on distance-derived contact sets rather than RMSD.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-001/reference.md)
- [Run configuration](../../../config/tasks/TASK-001/run_002_igdesign_20261123_115029_258435.json)
- [Workflow record](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/workflow.md)
- [Input manifest](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/logs/execution_summary.md)
- [Run code (`boltz_metrics.py`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/code/boltz_metrics.py)
- [Run code (`s0_annot_probe.py`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/code/s0_annot_probe.py)
- [Run code (`s0_annot_probe_v2.py`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/code/s0_annot_probe_v2.py)
- [Run code (`s0_prep_freeze.py`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/code/s0_prep_freeze.py)
- [Run code (`s1_identity_verification.py`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/code/s1_identity_verification.py)
- [Run code (`s2_candidate_qc.py`)](../../../runs/TASK-001/run_002_igdesign_20261123_115029_258435/code/s2_candidate_qc.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/specialist_vs_reference.md)
