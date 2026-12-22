# Task 15: Agent Scientist vs reference — MAPLE Diels-Alderase TS

[Benchmark definition](../../../definitions/TASK-015.md) · [Published reference data](../../../reference_data/TASK-015/reference.md)

This comparison evaluates the retained `TASK-015` Agent Scientist execution against the published reference criteria from Wang et al. (2026), *MAPLE*, *Chem. Sci.*.

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001` | Agent Scientist | `partial` | `Rejected` (30 normalized artifacts) | [config](../../../../config/tasks/TASK-015.json) · [run](../../../../runs/TASK-015/run_001/run.json) · [report](../../../../results/TASK-015/run_001/REPORT.md) · [metrics](../../../../results/TASK-015/run_001/metrics.json) · [evaluation](../../../../results/TASK-015/run_001/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_001`) | Outcome |
| --- | --- | --- | --- |
| TS frequency, IRC & forming C–C distance | 1 imaginary freq + IRC; C–C 2.0–2.2 A | `endo_TS` & `exo_TS` staged (`not_available`); stopped at `run_ts_search.py` import failure | **Not evaluated** |
| MLFF barrier error & endo/exo selectivity | MAE <= 1.5 kcal/mol; |ddG| >= 1.5–2.0 kcal/mol | `unavailable` (TS search did not execute) | **Not evaluated** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-015/run_001/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `7.5` | Sound mechanistic framing and target/motif selection for MAPLE Diels-Alderase TS. |
| Workflow planning | `1` (Correct) | `7.0` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `0` (Unsuccessful) | `3.0` | Stopped at run_ts_search.py import failure; no transition-state barrier completed. |
| Outcome | `0` (Rejected) | `1.5` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-015/run_001/metrics.json) · [Result report](../../../../results/TASK-015/run_001/REPORT.md) · [Result provenance](../../../../results/TASK-015/run_001/provenance.json) · [Evaluation JSON](../../../../results/TASK-015/run_001/evaluation.json)

## Summary figure

![TASK-015 Summary](../../../../results/TASK-015/run_001/artifacts/art031_matplotlib_20261222T105000Z_run_001_001_summary-figure.png)
