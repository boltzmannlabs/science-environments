# Evaluation report — TASK-013 / run_002_igdesign_legacy_11ba79c1058d

- **Task ID:** `TASK-013` (`task_013_c5_igdesign_cdr_redesign`)
- **Run ID:** `run_002_igdesign_legacy_11ba79c1058d`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | released Eculizumab-C5.csv rows named as numeric comparator |
| `workflow_planning` | 1 | Correct | 8.0 | budgets never pooled; computed rows placed beside released rows |
| `workflow_execution` | 1 | Successful | 7.5 | SEQRES bug and conda crash fixed; four stages exit 0 |
| `outcome` | 1 | Accepted | 7.5 | computed rows explicitly compared to released; n_full_recovery 0 |

## Run context

**Record 3**  Independent reconstruction route · normal agent.
**Chat-to-result support**  Yes · record 6.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** released Eculizumab-C5.csv rows named as numeric comparator

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-013-c5-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-013/reference.md), [workflow record](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Masked IgDesign native reconstruction of the Eculizumab heavy chain, in HCDR3-only and HCDR123 scopes with a 1-shot and a separate 100-sample pool each, would reproduce the released IgDesign recovery figures on the same reference and supply four designs for a shared structural panel.

The run reused the record 1 VH/VL pair and edit masks (HCDR3 97–111; HCDR1 26–33, HCDR2 51–58, HCDR3 97–111) on the 5I5K Fv with VL and framework fixed. The comparator was the released `Eculizumab-C5.csv` inverse-folding rows: HCDR3-only mean/max HCDR3 AAR 0.4828/0.5333 over 62 and HCDR123 HCDR1/2/3 0.625/0.75/0.4776 over 67. The expectation was that a local IgDesign run with the ACVR2B-holdout checkpoint would land near those values and that the top joint-AAR designs would be structurally plausible in the record 1 predictors.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** budgets never pooled; computed rows placed beside released rows

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-013/run_002_igdesign_legacy_11ba79c1058d.json), [workflow record](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/workflow.md), [input manifest](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/input_manifest.json), [run code (`.gitkeep`)](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/code/.gitkeep), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Four recorded steps: generate the HCDR3 pool, generate the HCDR123 pool, measure position-aligned AAR, and hand four designs to the shared evaluation panel.

Each scope ran as two separate IgDesign executions (1-shot and 100-sample) so the two budgets could never be pooled. Raw CSVs and serialized sampling configs were retained for every execution. Recovery was computed as position-aligned per-CDR AAR with full-recovery counts, and the `aar_table.csv` placed each computed row next to the released IF row of the same scope. Selection of the four shared-panel designs was by CDR-AAR sum (top-2 per pool); their Boltz2 and ESMFold evaluation was delegated to record 1 so that AntiBMPNN and IgDesign candidates would be scored in one panel.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** SEQRES bug and conda crash fixed; four stages exit 0

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/logs/execution_summary.md), [run code (`.gitkeep`)](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/code/.gitkeep), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

All four IgDesign stages exited 0 and yielded 202 samples (101 per scope); getting there required fixing a SEQRES chain-ID column bug and bypassing a conda login-shell crash.

The first launch failed on `SEQRES info for chain H not found` because the generated SEQRES put the chain ID one column off from the parser's read position; a second launch died before inference in `conda.activate._get_deactivate_scripts` (TypeError) with a non-locking `echo` standing in for `flock`. Invoking the igdesign environment's python binary directly under a real `flock` resolved both, and the four configs (hcdr3_1shot, hcdr123_1shot, hcdr3_100, hcdr123_100) then ran to completion. The AAR table has 14 rows (8 computed, 6 released) and `benchmark_comparison.csv` is byte-identical to it. Packaging later fixed a cross-run path so that run_002 references its own byte-identical copy of `Eculizumab-C5.csv` (SHA-256 `787d4406…`).

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** computed rows explicitly compared to released; n_full_recovery 0

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

HCDR3-only 1-shot AAR was 0.4667; the 100-pool reached mean 0.5193 and max 0.6667 against the released 0.4828/0.5333; HCDR123 1-shot HCDR1/2/3 were 0.625/0.5/0.5333 and the pool 0.645/0.725/0.516 with maxima 0.75/0.875/0.6667.

No sample recovered a CDR fully in any pool (n_full_recovery 0 throughout). Against the released HCDR123 row (HCDR1 0.625/0.625, HCDR2 0.75/0.75, HCDR3 0.4776/0.5333), the local pool was higher on HCDR1 and HCDR3 maxima and lower on HCDR2 mean. The four designs passed to record 1 were ig_hcdr3_s002, ig_hcdr3_s031, ig_hcdr123_s063 and ig_hcdr123_s069. Affinity was not measured. Run status `completed`, lineage "Independent completed generation run", `evaluated_in: run_001_antibmpnn_matched`.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-013-c5-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-013/reference.md)
- [Run configuration](../../../config/tasks/TASK-013/run_002_igdesign_legacy_11ba79c1058d.json)
- [Workflow record](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/workflow.md)
- [Input manifest](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/logs/execution_summary.md)
- [Run code (`.gitkeep`)](../../../runs/TASK-013/run_002_igdesign_legacy_11ba79c1058d/code/.gitkeep)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/specialist_vs_reference.md)
