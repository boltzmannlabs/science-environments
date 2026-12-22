# Task 14: Agent Scientist vs reference — EnerZyme SAM MTase barrier

[Benchmark definition](../../../definitions/TASK-014.md) · [Published reference data](../../../reference_data/TASK-014/reference.md)

This comparison evaluates the retained `TASK-014` Agent Scientist execution against the published reference criteria from Luo & Kulik (2026), *Enerzyme* (arXiv:2607.01362).

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_20261218T090000Z` | Agent Scientist | `partial` | `Rejected` (15 normalized artifacts) | [config](../../../../config/tasks/TASK-014.json) · [run](../../../../runs/TASK-014/run_20261218T090000Z/run.json) · [report](../../../../results/TASK-014/run_20261218T090000Z/REPORT.md) · [metrics](../../../../results/TASK-014/run_20261218T090000Z/metrics.json) · [evaluation](../../../../results/TASK-014/run_20261218T090000Z/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_20261218T090000Z`) | Outcome |
| --- | --- | --- | --- |
| Reactive NNP barrier MAE & TS geometry | MAE <= 1.5–2.0 kcal/mol; TS bond error < 0.05 A | Blocked (MACE ANI-CC incompatible/invalid for S/Mg; no QM/MM configured) | **Fail** |
| Catalytic vs uncatalyzed barrier | dE_enzyme < dE_uncatalyzed (< 1,000 DFT configs) | Surrogate `COMT 3BWM` 6-pt `B3LYP/def2-SVP` scan (`17` atoms, `66` electrons; `3.0 A`: `RHF -418.8659 Eh`, `B3LYP -421.5032 Eh`) | **Partial** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-014/run_20261218T090000Z/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `8.0` | Sound mechanistic framing and target/motif selection for EnerZyme SAM MTase barrier. |
| Workflow planning | `1` (Correct) | `7.5` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `0` (Unsuccessful) | `5.5` | Primary electrostatics-aware reactive NNP barrier blocked for S/Mg; surrogate 6-point catechol-methyl B3LYP/def2-SVP scan recorded. |
| Outcome | `0` (Rejected) | `3.5` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-014/run_20261218T090000Z/metrics.json) · [Result report](../../../../results/TASK-014/run_20261218T090000Z/REPORT.md) · [Result provenance](../../../../results/TASK-014/run_20261218T090000Z/provenance.json) · [Evaluation JSON](../../../../results/TASK-014/run_20261218T090000Z/evaluation.json)

## Summary figure

![TASK-014 Summary](../../../../results/TASK-014/run_20261218T090000Z/artifacts/art016_matplotlib_20261222T105000Z_run-20261218t090000z_20261218t090000z_summary-figure.png)
