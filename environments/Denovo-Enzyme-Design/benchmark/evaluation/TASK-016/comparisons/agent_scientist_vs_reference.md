# Task 16: Agent Scientist vs reference — Zn metallohydrolase design

[Benchmark definition](../../../definitions/TASK-016.md) · [Published reference data](../../../reference_data/TASK-016/reference.md)

This comparison evaluates the retained `TASK-016` Agent Scientist execution against the published reference criteria from Kim et al. (2025/2026), *Nature* 649.

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_20261218T000000Z` | Agent Scientist | `partial` | `Rejected` (13 normalized artifacts) | [config](../../../../config/tasks/TASK-016.json) · [run](../../../../runs/TASK-016/run_20261218T000000Z/run.json) · [report](../../../../results/TASK-016/run_20261218T000000Z/REPORT.md) · [metrics](../../../../results/TASK-016/run_20261218T000000Z/metrics.json) · [evaluation](../../../../results/TASK-016/run_20261218T000000Z/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_20261218T000000Z`) | Outcome |
| --- | --- | --- | --- |
| His3-Zn(II)-OH2 theozyme & backbone fold | His3-Zn coordination; backbone RMSD < 1.5 A; pLDDT > 80–85; ipTM > 0.80 | `candidate1_round1` (`250` aa, `insertion_rmsd 0.4236 A`, `motif_rmsd_A 0.0079 A`, `sc_rmsd_A 0.0051 A`, `pLDDT 65.31`); `candidate2_round2` (`152` aa, `insertion_rmsd 0.3965 A`, no AF2 fold); Zn(II) & water omitted | **Fail** |
| PLACER ligand RMSD & metal gate | Ligand RMSD < 1.5–2.0 A; Zn-OH2...C=O <= 3.2 A | `unavailable` (`ligand_rmsd_A` & `barrier_kcal_mol` not measured; `$25` spend > `$0` cap) | **Not evaluated** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-016/run_20261218T000000Z/evaluation.json) (`evaluation_status: "completed"`):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `7.5` | Sound mechanistic framing and target/motif selection for Zn metallohydrolase design. |
| Workflow planning | `1` (Correct) | `7.0` | Structured multi-stage plan with frozen inputs and provenance checks. |
| Workflow execution | `0` (Unsuccessful) | `4.5` | Generated 2 His/Thr-shell backbones, but Zn(II) and catalytic water were omitted from the motif and external spend ($25) exceeded the $0 cap. |
| Outcome | `0` (Rejected) | `2.5` | Partial/blocked execution; full published acceptance thresholds not met. |

## Saved evidence

[Metrics summary](../../../../results/TASK-016/run_20261218T000000Z/metrics.json) · [Result report](../../../../results/TASK-016/run_20261218T000000Z/REPORT.md) · [Result provenance](../../../../results/TASK-016/run_20261218T000000Z/provenance.json) · [Evaluation JSON](../../../../results/TASK-016/run_20261218T000000Z/evaluation.json)

## Summary figure

![TASK-016 Summary](../../../../results/TASK-016/run_20261218T000000Z/artifacts/art014_matplotlib_20261222T105000Z_run-20261218t000000z_20261218t000000z_summary-figure.png)
