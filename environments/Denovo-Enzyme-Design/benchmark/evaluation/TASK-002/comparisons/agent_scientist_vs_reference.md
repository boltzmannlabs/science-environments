# Task 2: Agent Scientist vs reference — cysteine hydrolase design

[Benchmark definition](../../../definitions/TASK-002.md) · [Published reference data](../../../reference_data/TASK-002/reference.md)

This comparison evaluates the retained `TASK-002` Agent Scientist execution (`Denovo_2`) against the published selection boundaries and reference observations from Ahern et al., *Nature Methods* 23, 96–105 (2026), Figure 4b, Figure S12, and Supplementary Information section D.2.

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_rfd2_mpnn_placer_20261203_093411_ddb46a` | Agent Scientist (`Denovo_2`, local RFdiffusion2/LigandMPNN/PLACER + hosted Boltzmann fold) | `partial` (round-1 pipeline complete; multi-cycle refinement not run) | `Rejected` (`0` qualified designs) | [config](../../../../config/tasks/TASK-002.json) · [run](../../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/run.json) · [report](../../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/REPORT.md) · [evaluation](../../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Published reference / filter | Observed value (`run_001_rfd2_mpnn_placer_20261203_093411_ddb46a`) | Outcome | Interpretation |
| --- | --- | --- | --- | --- |
| Global structural agreement | Selection `< 1.5 Å`; Eta1 reference `0.57 Å` (AF2 vs design) | `TASK002_des0`: **`12.03 Å`**; `TASK002_des1`: **`21.05 Å`** (Boltzmann PSP vs RFD2 backbone) | **Fail** | Far outside the `< 1.5 Å` boundary; only 1 backbone and 2 unrefined round-1 sequences were sampled without multi-cycle FastRelax/redesign. |
| Catalytic-residue Cα recovery | Selection `< 1.0 Å` (globally aligned) | `TASK002_des0`: **`4.31 Å`**; `TASK002_des1`: **`12.62 Å`** (6 catalytic residues) | **Fail** | Global fold divergence prevents catalytic Cα recovery. |
| Motif heavy-atom recovery | Selection `< 1.0 Å` (motif-aligned) | `backbone_0`: **`2.826 Å`** (53 heavy atoms via `.trb` mapping) | **Fail** | Internal covalent and oxyanion distances match preparation (`S–C4 1.812 Å`, H-bonds `2.85–2.92 Å`), but total 53-atom motif RMSD exceeds `1.0 Å`. |
| Acyl-enzyme oxyanion H-bond (`Cys N–O5`) | Filter `< 3.3 Å` median (PLACER `CY4`) | `TASK002_des0` (`XAC`, 50 models): **`4.679 Å`** median / `4.715 Å` mean (`3.974–5.254 Å`) | **Fail** | All 50 models exceed `3.3 Å`; regenerated catalytic side chains drift away from the prepared oxyanion-hole geometry (`2.915 Å`). |
| Acyl-enzyme oxyanion H-bond (`Gln Nε2–O5`) | Filter `< 3.5 Å` median (PLACER `CY4`) | `TASK002_des0` (`XAC`, 50 models): **`3.862 Å`** median / `4.115 Å` mean (`1.550–6.000 Å`) | **Fail** | Both median and mean exceed `3.5 Å` with high dispersion across the 50 samples. |
| Catalytic triad (`Cys Sγ–His Nδ1`) | Filter `< 3.8 Å` median (PLACER) | `unavailable` | **Not evaluated** | Not extracted in the `Denovo_2` evaluation script; not substituted with an estimate. |
| Catalytic triad (`His Nε2–Asn Oδ1`) | Filter `< 3.3 Å` median (PLACER) | `unavailable` | **Not evaluated** | Not extracted in the `Denovo_2` evaluation script; not substituted with an estimate. |
| Structural similarity (TM-score) | `0.53` vs PDB `5K7V` (Figure 4b observation) | `unavailable` | **Not evaluated** | No PDB TM-score search executed in `Denovo_2`. |
| Input, chemistry & sampling integrity | Preserve 30 fixed atoms, explicit covalent `TI`/`acyl` states, 6/6 catalytic identities, 50 samples/state | `0.0 Å` displacement (30/30 atoms); `6/6` identities preserved; `50 + 50` PLACER models completed | **Pass** | Technical execution and covalent-state chemistry preparation were verified with full provenance. |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/evaluation.json):

| Stage | Classification | Regression (0–10) | Rationale |
| --- | :---: | ---: | --- |
| Hypothesis generation | `1` (Valid) | `8.5` | Correct `1PPN` catalytic mask (30/30 fixed atoms), explicit `R`-stereochemistry −1 oxyanion tetrahedral intermediate (`XTI`) converged to all tolerances, and chemically sound post-collapse thioester (`XAC`). |
| Workflow planning | `1` (Correct) | `7.5` | Matched the published RFdiffusion2 → LigandMPNN → independent fold → 50+50 PLACER workflow with explicit claim limits and capacity-aware execution, but omitted multi-backbone screening, refinement cycles >1, TM-score search, and triad distance extraction. |
| Workflow execution | `1` (Successful) | `7.5` | Executed real computations end-to-end across all 6 stages (1 backbone, 2 sequences, 2 hosted folds, 100 PLACER ensemble models) with systematic debugging and honest reporting; formal controller reviewer re-acceptance remains pending. |
| Outcome | `0` (Rejected) | `2.5` | Zero designs met `TASK-002` global Cα RMSD (`< 1.5 Å`), catalytic Cα RMSD (`< 1.0 Å`), motif heavy-atom RMSD (`< 1.0 Å`), or acyl-enzyme oxyanion H-bond (`< 3.3 / < 3.5 Å`) criteria. |

## Saved evidence

[Benchmark comparison table](../../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/benchmark_comparison.csv) · [Candidate summary](../../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/candidates.csv) · [Individual metrics](../../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/metrics.csv) · [Result report](../../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/REPORT.md) · [Result provenance](../../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/provenance.json)

## Summary figure

![TASK-002 Summary](../../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/artifacts/art014_matplotlib_20261222T105000Z_run_001_rfd2_mpnn_placer_rfd173_summary-figure.png)
