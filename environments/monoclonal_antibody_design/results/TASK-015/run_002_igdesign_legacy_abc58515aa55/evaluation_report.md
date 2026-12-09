# Evaluation report — TASK-015 / run_002_igdesign_legacy_abc58515aa55

- **Task ID:** `TASK-015` (`task_015_il36r_igdesign_cdr_redesign`)
- **Run ID:** `run_002_igdesign_legacy_abc58515aa55`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | per-CDR recovery question; native again the evaluator key |
| `workflow_planning` | 1 | Correct | 8.5 | per-CDR maxima kept as explicitly separate statistics |
| `workflow_execution` | 1 | Successful | 9.0 | 101 mask-verified; audit corrected no numbers |
| `outcome` | 1 | Accepted | 7.5 | structural values live in record 5 only |

## Run context

**Record 2**  IgDesign HCDR123 masked native reconstruction · normal agent.
**Chat-to-result support**  Yes · record 8.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** per-CDR recovery question; native again the evaluator key

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-015/reference.md), [workflow record](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Masking all three Spesolimab heavy CDRs (GYSFTSSW, INPGNVRT, TVVFYGEPYFPY) together on the 6U6U Fv would give per-CDR recovery rates that differ from the HCDR3-only case and a summed-CE ranking that identifies a three-member structural panel.

The second lane asked how IgDesign behaves when HCDR1 25–32, HCDR2 50–57 and HCDR3 96–107 are masked simultaneously with framework, whole VL and IL-36R protected: whether the easier HCDR1/HCDR2 loops are recovered at high rate while the 12-residue HCDR3 stays low, and whether a pooled 100-sample pool contains sequences that recover each CDR well even if no single sample recovers all three. The native was again the evaluator key and structural evaluation was deferred to record 5.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** per-CDR maxima kept as explicitly separate statistics

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-015/run_002_igdesign_legacy_abc58515aa55.json), [workflow record](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/workflow.md), [input manifest](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/input_manifest.json), [run code (`compute_aar.py`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/code/compute_aar.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The same two-budget IgDesign configuration pattern as record 1 applied to the HCDR123 mask, per-CDR position-aligned AAR with separate per-CDR maxima, and selection of three panel members by ascending summed CDR cross-entropy over distinct sequences.

The agent kept the per-CDR maxima explicitly as separate statistics that need not occur in one sequence, so that best-of-100 could not be read as a single best design, and carried the three lowest summed-CE designs into the record-5 panel. Reference backbone and conditioning were identical to record 1 (6U6U Fv, light-chain and antigen conditioning on), making the two lanes comparable within generator.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** 101 mask-verified; audit corrected no numbers

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/logs/execution_summary.md), [run code (`compute_aar.py`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/code/compute_aar.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

IgDesign returned 1 sample 1-shot and 100 samples in the pool, 101 mask-verified; per-CDR AAR and per-CDR maxima were computed, and three distinct sequences (igdesign_hcdr123_top1–top3) were selected by summed CE for the record-5 panel.

Generation completed without failure. Record 8's audit verified the package and corrected no numbers in this run. Lineage is "Independent completed generation run" with no parent; the run is a base run in the cross-run benchmark and in record 6's `base_vs_specialist.json`.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** structural values live in record 5 only

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

1-shot AAR HCDR1/HCDR2/HCDR3 0.7500/0.6250/0.5833; per-CDR maxima over 100 samples 1.0000/0.7500/0.8333. No structural value in this run; in record 5 igdesign_hcdr123_top1 reached Fv 0.5538 Å, top2 Fv 0.5912 Å (HCDR3 0.6926 Å, the lowest candidate HCDR3 of the panel) and top3 Fv 0.5669 Å, against the native control's 0.3178 Å.

Status `completed`, computational evaluation, affinity not measured. Not established: whole-Fv geometry from this record alone, any comparison to the published predictor rows, binding or function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-015/reference.md)
- [Run configuration](../../../config/tasks/TASK-015/run_002_igdesign_legacy_abc58515aa55.json)
- [Workflow record](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/workflow.md)
- [Input manifest](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/logs/execution_summary.md)
- [Run code (`compute_aar.py`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/code/compute_aar.py)
- [Run code (`hcdr123_100.yaml`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/code/hcdr123_100.yaml)
- [Run code (`hcdr123_1shot.yaml`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/code/hcdr123_1shot.yaml)
- [Run code (`run_igdesign.py`)](../../../runs/TASK-015/run_002_igdesign_legacy_abc58515aa55/code/run_igdesign.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/specialist_vs_reference.md)
