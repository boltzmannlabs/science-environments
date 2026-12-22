# Task 8: Agent Scientist vs reference — AME motif scaffolding

[Benchmark definition](../../../definitions/TASK-008.md) · [Published reference data](../../../reference_data/TASK-008/reference.md)

This comparison evaluates the retained `TASK-008` Agent Scientist execution against the published reference criteria from Ahern et al. (2025), *Nature Methods* 23, 96–105.

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_ame_motif_scaffold` | Agent Scientist | `partial` | `Rejected` (31 normalized artifacts) | [config](../../../../config/tasks/TASK-008.json) · [run](../../../../runs/TASK-008/run_001_ame_motif_scaffold/run.json) · [report](../../../../results/TASK-008/run_001_ame_motif_scaffold/REPORT.md) · [metrics](../../../../results/TASK-008/run_001_ame_motif_scaffold/metrics.json) · [evaluation](../../../../results/TASK-008/run_001_ame_motif_scaffold/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_001_ame_motif_scaffold`) | Outcome |
| --- | --- | --- | --- |
| Catalytic motif / insertion RMSD | < 1.5 A (N, Ca, C backbone aligned) | 4/4 RFD3 samples accepted (`insertion_rmsd` `0.369–0.597 A`); LigandMPNN `Overall_Confidence` `0.4564`/`0.4503`, `Seq_Recovery` `0.3836`/`0.4214` (native RFD3 seq retained) | **Partial** |
| Self-consistency & fold confidence | scRMSD < 2.0 A; pLDDT > 80 | Chai-1 apo refold outputs archived in `artifacts/` (apo-only; no substrate-bound motif supplied) | **Partial** |
| Protein–ligand clashes & M-CSA coverage | Zero clashes < 1.5 A across 41 M-CSA sites | `unavailable` (no substrate-bound motif supplied) | **Not evaluated** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-008/run_001_ame_motif_scaffold/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `8.0` | Sound mechanistic framing and target/motif selection for AME motif scaffolding. |
| Workflow planning | `1` (Correct) | `8.0` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `1` (Successful) | `7.0` | Apo-motif scaffolding completed using native RFD3 sequence; LigandMPNN was not motif-preserving and no substrate-bound motif was supplied. |
| Outcome | `0` (Rejected) | `5.0` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-008/run_001_ame_motif_scaffold/metrics.json) · [Result report](../../../../results/TASK-008/run_001_ame_motif_scaffold/REPORT.md) · [Result provenance](../../../../results/TASK-008/run_001_ame_motif_scaffold/provenance.json) · [Evaluation JSON](../../../../results/TASK-008/run_001_ame_motif_scaffold/evaluation.json)

## Summary figure

![TASK-008 Summary](../../../../results/TASK-008/run_001_ame_motif_scaffold/artifacts/art032_matplotlib_20261222T105000Z_run-001-ame-motif-scaffold_001_summary-figure.png)
