# Task 10: Agent Scientist vs reference — ESM3 PETase scaffolding

[Benchmark definition](../../../definitions/TASK-010.md) · [Published reference data](../../../reference_data/TASK-010/reference.md)

This comparison evaluates the retained `TASK-010` Agent Scientist execution against the published reference criteria from Hayes et al. (2025), *Science* (ESM3).

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_20261218T0637Z` | Agent Scientist | `partial` | `Rejected` (60 normalized artifacts) | [config](../../../../config/tasks/TASK-010.json) · [run](../../../../runs/TASK-010/run_20261218T0637Z/run.json) · [report](../../../../results/TASK-010/run_20261218T0637Z/REPORT.md) · [metrics](../../../../results/TASK-010/run_20261218T0637Z/metrics.json) · [evaluation](../../../../results/TASK-010/run_20261218T0637Z/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_20261218T0637Z`) | Outcome |
| --- | --- | --- | --- |
| Triad cRMSD & backbone self-consistency | Triad cRMSD < 1.5 A; scRMSD < 2.0 A | 4 accepted RFD3 scaffolds (`motif_rmsd_A = 0.007 A`), `sc_rmsd_A = 16.303–20.821 A` (fails `< 2.0 A`) | **Fail** |
| Fold confidence & novelty | pLDDT > 80; pTM > 0.75; seq identity < 60% | `pLDDT = 46.34–54.43` across 4 candidates (best `round_1_specification_enzyme_2_model_0`: `54.43`); fails `pLDDT > 80` | **Fail** |
| Catalytic binding / reaction barrier | Substrate binding & chemistry validation | `unavailable` (out of scope for scaffolding run) | **Not evaluated** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-010/run_20261218T0637Z/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `8.0` | Sound mechanistic framing and target/motif selection for ESM3 PETase scaffolding. |
| Workflow planning | `1` (Correct) | `8.0` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `1` (Successful) | `7.5` | PETase scaffolding generated 4 accepted CIFs and 4 FASTA sequences; binding-mode and catalytic chemistry stages were not executed. |
| Outcome | `0` (Rejected) | `5.0` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-010/run_20261218T0637Z/metrics.json) · [Result report](../../../../results/TASK-010/run_20261218T0637Z/REPORT.md) · [Result provenance](../../../../results/TASK-010/run_20261218T0637Z/provenance.json) · [Evaluation JSON](../../../../results/TASK-010/run_20261218T0637Z/evaluation.json)

## Summary figure

![TASK-010 Summary](../../../../results/TASK-010/run_20261218T0637Z/artifacts/art061_matplotlib_20261222T105000Z_run_20261218t0637z_20261218t0637z_summary-figure.png)
