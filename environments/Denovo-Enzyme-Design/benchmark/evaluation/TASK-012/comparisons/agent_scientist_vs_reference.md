# Task 12: Agent Scientist vs reference — EnzyControl substrate backbone

[Benchmark definition](../../../definitions/TASK-012.md) · [Published reference data](../../../reference_data/TASK-012/reference.md)

This comparison evaluates the retained `TASK-012` Agent Scientist execution against the published reference criteria from Song et al. (2025), *EnzyControl* (arXiv:2510.25132).

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_20261218_enzycontrol` | Agent Scientist | `partial` | `Rejected` (2 normalized artifacts) | [config](../../../../config/tasks/TASK-012.json) · [run](../../../../runs/TASK-012/run_20261218_enzycontrol/run.json) · [report](../../../../results/TASK-012/run_20261218_enzycontrol/REPORT.md) · [metrics](../../../../results/TASK-012/run_20261218_enzycontrol/metrics.json) · [evaluation](../../../../results/TASK-012/run_20261218_enzycontrol/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_20261218_enzycontrol`) | Outcome |
| --- | --- | --- | --- |
| Designability & EC match | scRMSD < 2.0 A (>= 0.716); pLDDT > 80; EC match >= 0.504 | `Genzyme_Generation` submitted on `1VA4` chain A (`doc_id 6b24d5fa8ca12fe4cf9c87ff`); status returned invalid JSON | **Fail** |
| Generated structures & clash check | Zero ligand clashes (>= 1.5 A) | `unavailable` (`0` design artifacts returned) | **Not evaluated** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-012/run_20261218_enzycontrol/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `7.0` | Sound mechanistic framing and target/motif selection for EnzyControl substrate backbone. |
| Workflow planning | `1` (Correct) | `6.5` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `0` (Unsuccessful) | `2.5` | Genzyme_Generation job submitted (doc_id 6b24d5fa8ca12fe4cf9c87ff) as EnzyControl substitute, but status response was invalid JSON and no artifacts were returned. |
| Outcome | `0` (Rejected) | `1.0` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-012/run_20261218_enzycontrol/metrics.json) · [Result report](../../../../results/TASK-012/run_20261218_enzycontrol/REPORT.md) · [Result provenance](../../../../results/TASK-012/run_20261218_enzycontrol/provenance.json) · [Evaluation JSON](../../../../results/TASK-012/run_20261218_enzycontrol/evaluation.json)

## Summary figure

![TASK-012 Summary](../../../../results/TASK-012/run_20261218_enzycontrol/artifacts/art003_matplotlib_20261222T105000Z_run-20261218-enzycontrol_20261218_summary-figure.png)
