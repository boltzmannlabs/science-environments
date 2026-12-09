# Evaluation report — TASK-015 / run_001_igdesign_legacy_2ff959a69c74

- **Task ID:** `TASK-015` (`task_015_il36r_igdesign_cdr_redesign`)
- **Run ID:** `run_001_igdesign_legacy_2ff959a69c74`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | native kept as evaluator key; budgets separated |
| `workflow_planning` | 1 | Correct | 8.0 | AAR only over designed span; ascending CE selection |
| `workflow_execution` | 1 | Successful | 9.0 | 101 mask-verified; completed without a failed generation |
| `outcome` | 1 | Accepted | 7.5 | whole-Fv geometry deferred to record 5 |

## Run context

**Record 1**  IgDesign HCDR3 masked native reconstruction · normal agent.
**Chat-to-result support**  Yes · record 8.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** native kept as evaluator key; budgets separated

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-015/reference.md), [workflow record](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Genuine IgDesign masked native reconstruction of the Spesolimab HCDR3 on the 6U6U Fv backbone would recover the native 12-residue TVVFYGEPYFPY loop at a measurable rate under 1-shot and 100-sample budgets, with the native kept as evaluator key.

The normal agent's first IL-36R lane asked what fraction of the native HCDR3 (VH 0-based 96–107, full-H 97–108) IgDesign reproduces when that span is masked on the 6U6U Spesolimab Fv and conditioned on the native light chain and the IL-36R antigen, and whether the lowest-cross-entropy designs from a 100-sample pool are worth carrying into a structural panel. The native sequence was kept in the evaluator as the answer key rather than treated as a designed winner, and the structural half of the question was deliberately deferred to the shared Boltz2 panel in record 5.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** AAR only over designed span; ascending CE selection

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-015/run_001_igdesign_legacy_2ff959a69c74.json), [workflow record](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/workflow.md), [input manifest](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/input_manifest.json), [run code (`compute_aar.py`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/code/compute_aar.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Two saved IgDesign configurations (one-sample and 100-sample), per-position identity scoring against the native HCDR3, and a selection rule of ascending HCDR3 cross-entropy loss over distinct recorded sequences, taking three panel members for the record-5 evaluation.

The agent kept the 1-shot and best-of-100 executions separate with their own saved configs so that the two budgets could not be pooled, scored AAR only over the designed span so that the protected framework and VL could not inflate recovery, and ranked the pool by the generator's own CE loss for the three-member panel slot. Reference PDB 6U6U (2.31 Å, chains H 221 aa, L 214 aa, R 197 aa) supplied both the backbone and the native sequences; the IL-36R construct was the D1–D2 domain (UniProt Q9HB29 residues 21–217).

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** 101 mask-verified; completed without a failed generation

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/logs/execution_summary.md), [run code (`compute_aar.py`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/code/compute_aar.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

IgDesign returned 1 sample in the 1-shot run and 100 in the pool run, all mask-verified; HCDR3 AAR was computed for all 101. Three distinct sequences were selected by ascending HCDR3 CE loss and handed to the record-5 panel as igdesign_hcdr3_top1–top3.

The execution completed without a failed generation. Record 8's audit (16 November) later verified this package without rerunning IgDesign: `run.json` aliases were made resolvable, hashes were refreshed, and the per-run `report.md` was checked to carry grounded numbers only. The run completed as an independent generation with `lineage.relationship` "Independent completed generation run" and no parent runs; the cross-run task benchmark (`cross_run/agent_scientist_vs_specialist.md`) lists it as a base run.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** whole-Fv geometry deferred to record 5

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

HCDR3 AAR 0.5833 1-shot and 0.8333 as the maximum over the 100-sample pool (7/12 and 10/12 positions). No structural value is recorded in this run; the three selected panel members were folded in record 5, where igdesign_hcdr3_top1 reached Fv 0.4578 Å and top2 Fv 0.4914 Å against the native control's 0.3178 Å.

The report states these are computational measurements and affinity was not measured. Status: `completed`, `evidence_type` computational evaluation. Not established: whole-Fv geometry from this run alone (deferred to record 5), any comparison to the published ABB2/ABB3/ABB3-LM/ESMFold rows (the released CSV carries no per-case AAR row), and any binding or function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-015/reference.md)
- [Run configuration](../../../config/tasks/TASK-015/run_001_igdesign_legacy_2ff959a69c74.json)
- [Workflow record](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/workflow.md)
- [Input manifest](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/logs/execution_summary.md)
- [Run code (`compute_aar.py`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/code/compute_aar.py)
- [Run code (`hcdr3_100.yaml`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/code/hcdr3_100.yaml)
- [Run code (`hcdr3_1shot.yaml`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/code/hcdr3_1shot.yaml)
- [Run code (`run_igdesign.py`)](../../../runs/TASK-015/run_001_igdesign_legacy_2ff959a69c74/code/run_igdesign.py)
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
