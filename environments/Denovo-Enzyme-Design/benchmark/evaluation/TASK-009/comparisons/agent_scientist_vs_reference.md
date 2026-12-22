# Task 9: Agent Scientist vs reference — MotifBench-30 scaffolding

[Benchmark definition](../../../definitions/TASK-009.md) · [Published reference data](../../../reference_data/TASK-009/reference.md)

This comparison evaluates the retained `TASK-009` Agent Scientist execution against the published reference criteria from Zheng et al. (2025), *MotifBench* (arXiv:2502.12479).

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_20261221T120608Z` | Agent Scientist | `partial` | `Rejected` (26 normalized artifacts) | [config](../../../../config/tasks/TASK-009.json) · [run](../../../../runs/TASK-009/run_20261221T120608Z/run.json) · [report](../../../../results/TASK-009/run_20261221T120608Z/REPORT.md) · [metrics](../../../../results/TASK-009/run_20261221T120608Z/metrics.json) · [evaluation](../../../../results/TASK-009/run_20261221T120608Z/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_20261221T120608Z`) | Outcome |
| --- | --- | --- | --- |
| Motif RMSD & foldability | motifRMSD <= 1.0 A; scRMSD <= 2.0 A; pLDDT >= 75–80 | `1BCF_des1`: `motif_rmsd_A = 0.0067 A`, `pLDDT = 85.67`, `pTM = 0.77`; `1BCF_des0`: `motif_rmsd_A = 0.0067 A`, `pLDDT = 54.97`, `pTM = 0.41`; `1PRW` & `1YCR` yielded `0` accepted candidates | **Fail** |
| Full-chain scRMSD | scRMSD <= 2.0 A | `unavailable` (diffused backbone lacks valid residue mapping) | **Not evaluated** |
| MotifBench aggregate score | ProtPardelle-1c 28.16; RFdiffusion 21.27 (30 cases) | Subset run only (`1BCF`, `1PRW`, `1YCR`, `5` jobs, `$981` spend); aggregate score `unavailable` | **Rejected** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-009/run_20261221T120608Z/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `7.5` | Sound mechanistic framing and target/motif selection for MotifBench-30 scaffolding. |
| Workflow planning | `1` (Correct) | `7.5` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `0` (Unsuccessful) | `5.5` | MotifBench subset run: 1BCF_des0 folded (pLDDT 54.97) while 1PRW and 1YCR yielded zero accepted candidates. |
| Outcome | `0` (Rejected) | `3.5` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-009/run_20261221T120608Z/metrics.json) · [Result report](../../../../results/TASK-009/run_20261221T120608Z/REPORT.md) · [Result provenance](../../../../results/TASK-009/run_20261221T120608Z/provenance.json) · [Evaluation JSON](../../../../results/TASK-009/run_20261221T120608Z/evaluation.json)

## Summary figure

![TASK-009 Summary](../../../../results/TASK-009/run_20261221T120608Z/artifacts/art027_matplotlib_20261222T105000Z_run_20261221t120608z_20261221t120608z_summary-figure.png)
