# Task 11: Agent Scientist vs reference — PLACER ensemble preorganization

[Benchmark definition](../../../definitions/TASK-011.md) · [Published reference data](../../../reference_data/TASK-011/reference.md)

This comparison evaluates the retained `TASK-011` Agent Scientist execution against the published reference criteria from Anishchenko et al. (2025), *PNAS*; Lauko et al. (2025), *Science*.

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001` | Agent Scientist | `partial` | `Rejected` (15 normalized artifacts) | [config](../../../../config/tasks/TASK-011.json) · [run](../../../../runs/TASK-011/run_001/run.json) · [report](../../../../results/TASK-011/run_001/REPORT.md) · [metrics](../../../../results/TASK-011/run_001/metrics.json) · [evaluation](../../../../results/TASK-011/run_001/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_001`) | Outcome |
| --- | --- | --- | --- |
| PLACER pRMSD & ligand RMSD | Ligand RMSD < 2.0 A (strict < 1.5 A); sidechain RMSD < 1.0 A | `5AN7` apo ensemble: `motif_rmsd_A = 0.0903–0.1036 A`, `sc_rmsd_A = 0.1079–0.1609 A`, `pLDDT = 0.976–0.981`; holo ensemble `pRMSD` median `3.787` | **Partial** |
| Protected residue identity & de novo design | Matching K83/Y51/N110/Y180 numbering; de novo design | Numbering mismatch on `5AN7` chain A (`51/83/110/180 = TYR/TYR/LYS/GLU`); ensemble screening only, not de novo design | **Fail** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-011/run_001/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `7.5` | Sound mechanistic framing and target/motif selection for PLACER ensemble preorganization. |
| Workflow planning | `1` (Correct) | `7.5` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `0` (Unsuccessful) | `5.0` | PLACER screened 5AN7 apo/holo ensembles rather than de novo design; protected residue numbering mismatch between manifest and 5AN7 chain A. |
| Outcome | `0` (Rejected) | `3.0` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-011/run_001/metrics.json) · [Result report](../../../../results/TASK-011/run_001/REPORT.md) · [Result provenance](../../../../results/TASK-011/run_001/provenance.json) · [Evaluation JSON](../../../../results/TASK-011/run_001/evaluation.json)

## Summary figure

![TASK-011 Summary](../../../../results/TASK-011/run_001/artifacts/art016_matplotlib_20261222T105000Z_run_001_001_summary-figure.png)
