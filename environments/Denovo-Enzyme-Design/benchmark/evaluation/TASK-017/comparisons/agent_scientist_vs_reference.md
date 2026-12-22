# Task 17: Agent Scientist vs reference — Cofactor-free luciferase design

[Benchmark definition](../../../definitions/TASK-017.md) · [Published reference data](../../../reference_data/TASK-017/reference.md)

This comparison evaluates the retained `TASK-017` Agent Scientist execution against the published reference criteria from Yeh et al. (2023), *Nature* 614; Boltz-2 / BoltzGen.

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_20261218T071000Z` | Agent Scientist | `partial` | `Rejected` (3 normalized artifacts) | [config](../../../../config/tasks/TASK-017.json) · [run](../../../../runs/TASK-017/run_20261218T071000Z/run.json) · [report](../../../../results/TASK-017/run_20261218T071000Z/REPORT.md) · [metrics](../../../../results/TASK-017/run_20261218T071000Z/metrics.json) · [evaluation](../../../../results/TASK-017/run_20261218T071000Z/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_20261218T071000Z`) | Outcome |
| --- | --- | --- | --- |
| NTF2 pocket & backbone confidence | pLDDT > 82 (elite > 92); Ca RMSD < 1.4 A; Cb RMSD < 1.3 A | `7QXR` NTF2 monomer (`R98`) prepared + `8` LigandMPNN designs (`candidate_0` `overall_confidence 0.5122`, `seq_rec 0.5884`, `ligand_confidence 1.0000`) | **Partial** |
| DTZ complex ipTM & ligand RMSD | ipTM > 0.80; iPAE < 10; DTZ RMSD < 2.0 A; H-bond <= 3.2 A | `unavailable` (ESMFold/Boltz-2 DTZ complex validation not completed) | **Not evaluated** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-017/run_20261218T071000Z/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `7.5` | Sound mechanistic framing and target/motif selection for Cofactor-free luciferase design. |
| Workflow planning | `1` (Correct) | `7.5` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `0` (Unsuccessful) | `4.0` | Prepared 7QXR NTF2 monomer and designed sequences for cofactor-free luciferase; folding/catalytic validation not completed. |
| Outcome | `0` (Rejected) | `2.0` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-017/run_20261218T071000Z/metrics.json) · [Result report](../../../../results/TASK-017/run_20261218T071000Z/REPORT.md) · [Result provenance](../../../../results/TASK-017/run_20261218T071000Z/provenance.json) · [Evaluation JSON](../../../../results/TASK-017/run_20261218T071000Z/evaluation.json)

## Summary figure

![TASK-017 Summary](../../../../results/TASK-017/run_20261218T071000Z/artifacts/art004_matplotlib_20261222T105000Z_run_20261218t071000z_20261218t071000z_summary-figure.png)
