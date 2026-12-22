# Task 13: Agent Scientist vs reference — NAC/LEF MD screening

[Benchmark definition](../../../definitions/TASK-013.md) · [Published reference data](../../../reference_data/TASK-013/reference.md)

This comparison evaluates the retained `TASK-013` Agent Scientist execution against the published reference criteria from Listov et al. (2025), *Nature* (`9HVB`); Poleto & Lemkul (2022), *TUPA*.

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_nac_lef_md_20261218T065000Z` | Agent Scientist | `partial` | `Rejected` (65 normalized artifacts) | [config](../../../../config/tasks/TASK-013.json) · [run](../../../../runs/TASK-013/run_001_nac_lef_md_20261218T065000Z/run.json) · [report](../../../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/REPORT.md) · [metrics](../../../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/metrics.json) · [evaluation](../../../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_001_nac_lef_md_20261218T065000Z`) | Outcome |
| --- | --- | --- | --- |
| NAC distance & attack angle | d_a <= 3.2–3.5 A; BD 105 +/- 10 deg (or 160–180 deg) | Protein-only `4BS0` chain A `50`-step (`0.1 ps`, `6` frames) MD; `6NT` TS-analog ligand blocked (`No template found for residue (6NT)`) | **Fail** |
| Active-site RMSD & TUPA electric field | RMSD < 0.5–1.0 A; |E_proj| aligned with TS dipole | `unavailable` (MD screening incomplete) | **Not evaluated** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `7.5` | Sound mechanistic framing and target/motif selection for NAC/LEF MD screening. |
| Workflow planning | `1` (Correct) | `7.5` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `0` (Unsuccessful) | `4.0` | MD screening blocked on 6NT template / Amber sander issue; awaiting template fix or sander repair. |
| Outcome | `0` (Rejected) | `2.0` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/metrics.json) · [Result report](../../../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/REPORT.md) · [Result provenance](../../../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/provenance.json) · [Evaluation JSON](../../../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/evaluation.json)

## Summary figure

![TASK-013 Summary](../../../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/artifacts/art064_matplotlib_20261222T105000Z_run-001-nac-lef-md-20261218t065000z_001_summary-figure.png)
