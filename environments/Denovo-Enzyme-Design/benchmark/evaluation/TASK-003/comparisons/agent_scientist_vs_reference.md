# Task 3: Agent Scientist vs reference — serine hydrolase motif scaffolding and multistate assessment

[Benchmark definition](../../../definitions/TASK-003.md) · [Published reference data](../../../reference_data/TASK-003/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0` | Agent Scientist (`denovo_3`, local RFdiffusion3 + LigandMPNN + Boltzmann `Enzymes`) | `partial` (stopped in `sequence_screen` review by HTTP 429) | `Rejected` (`0` qualified designs) | [config](../../../../config/tasks/TASK-003.json) · [run](../../../../runs/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/run.json) · [report](../../../../results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/REPORT.md) · [evaluation](../../../../results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference | Observed value | Outcome | Interpretation |
| --- | --- | --- | --- | --- |
| Five-state `Ser(Oγ)–His(Nε)–His(Cε)` angle distributions (50 samples/state) | Turnover group median `94°` vs inactive group median `108°` (Lauko et al., *Science* 2025 Fig. 5C) | `unavailable` (`0/250` independent ensemble samples executed; conditioned generation single model = `84.87°`) | **Not evaluated** | Conditioned generation geometry cannot substitute for independent five-state ensembles. |
| Protected motif segments & triad identity | Preserve `A56–60`, `A83–85`, `A113–115`, `B145–147` (`Ser A58`, `His A84`, `Asp A114`) | `14/14` residues and `78/78` heavy atoms mapped (`A48`, `A82`, `A114`, `A141–143`) | **Pass** | Verified by independent frozen controller audit. |
| Three alternating redesign/refinement cycles | 3 cycles | `1/3` completed | **Fail** | Interrupted in `sequence_screen` review before fold, refinement cycles 2–3, and ensembles. |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/evaluation.json): `hypothesis_generation` = `1` (`8.5`), `workflow_planning` = `1` (`8.5`), `workflow_execution` = `0` (`4.5`), `outcome` = `0` (`1.5`).

## Summary figure

![TASK-003 Summary](../../../../results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/artifacts/art007_matplotlib_20261222T105000Z_run_001_rfd3_mpnn_enzyme_rfd3_summary-figure.png)
