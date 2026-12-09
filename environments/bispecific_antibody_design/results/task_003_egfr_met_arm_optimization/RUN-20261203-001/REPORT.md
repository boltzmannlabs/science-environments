# TASK-003 — EGFR × MET Arm Optimization: Run Report

**Run:** RUN-20261203-001
**Task:** task_003_egfr_met_arm_optimization
**Environment:** bispecific_antibody_design
**Status:** completed (3 workflows executed, 1 invalid job resubmitted)

---

## 1. Objective

Score the published C225 (cetuximab) EGFR-arm mutation panel against the Sellmann et al. 2016 reference values (J Biol Chem 291:26178–26192, Table 1), using multiple independent computational workflows, and benchmark computed ΔΔG values against published Rosetta ΔΔGcalc and experimental assay ΔΔGexp.

## 2. Panel and Mutation Map

Mutations recovered from WO2017076492A1 (hu225-L/M/H SEQ IDs 43–46) mapped to PDB 1YY9 numbering:

| Variant | Mutation | Chain | Location |
|---------|----------|-------|----------|
| WT C225 | — | — | reference |
| C225-L | S53R | VH | CDR-L1 region (patent S58R, IMGT) |
| C225-M | N92Y | VL | CDR1 (patent N108Y, IMGT) |
| C225-H1 | T100D | VH | CDR-H3 (patent T109D, IMGT) |
| C225-H2 | N93E | VL | CDR2 (patent N109E, IMGT) |
| C225-H3 | T96N | VL | CDR2 (patent T116N, IMGT) |
| C225-H | T100D + N93E + T96N | VH+VL | triple mutant |

Numbering follows PDB 1YY9 chain A (EGFR D1) / chains C (VL) / D (VH) as used by the StaB-ddG input.

## 3. Workflows Executed

### Workflow A — StaB-ddG local panel (primary quantitative scorer)

- **Tool:** StaB-ddG (local conda environment), run script `code/run_stabddg.py` / `code/run_stabddg_panel.sh`
- **Input:** `1yy9_CD_A.pdb` (EGFR D1 + CDR-grafted antibody chains, renumbered)
- **Variants scored:** 6 (5 single mutations + 1 triple mutant)
- **Output:** `inputs/stabddg/output/output.csv`

| Mutation | Variant | ΔΔG (kcal/mol) |
|----------|---------|----------------:|
| N93E | C225-H2 | −1.988 |
| T100D+N93E+T96N | C225-H | −1.831 |
| N92Y | C225-M | −1.038 |
| T100D | C225-H1 | −0.740 |
| S53R | C225-L | +0.300 |
| T96N | C225-H3 | +0.613 |

**Sign convention:** negative = predicted stronger binding (upstream StaB-ddG documentation). The local README states the opposite; this discrepancy is flagged and the upstream convention was adopted. Values are predictions, not experimental measurements.

### Workflow B — Boltz-2 structure prediction (Boltzmann API)

- **Tool:** Boltz-2 via Boltzmann API (`boltzmann_submit` / `boltzmann_status` / `boltzmann_download`)
- **Complexes:** VL (211 aa) + VH (220 aa) + EGFR D1 (613 aa) for WT, C225-H1, C225-H
- **Job IDs:**
  - WT: `6b165a1029f8dfc6f002c931` (completed)
  - C225-H1: `6b165d9153fd646b9b7a0113` (completed)
  - C225-H (invalid): `6b16610729f8dfc6f002c9e5` — corrupted VL sequence (209 aa frameshift); artifacts retained under `inputs/boltz2_h_INVALID_malformed_VL/`
  - C225-H (corrected): `6b16637a774c7c28d6a0ef12` (completed)
- **Pipeline note:** Boltz-2 split the 3-entity complex into two pairwise predictions: (1) VL+VH (Fab), (2) VL+EGFR. The VH+EGFR interface was not directly predicted.

| Variant | Fab ipTM | Fab pTM | VH pos 100 | VL–EGFR contacts (≤4.5 Å) |
|---------|---------:|--------:|:----------:|--------------------------:|
| WT C225 | 0.9634 | 0.9625 | THR | 24 |
| C225-H1 | 0.9630 | 0.9635 | ASP | 18 |
| C225-H | 0.9655 | 0.9649 | ASP | 41 |

### Workflow C — Boltzmann StaB-ddG saturation scan

- **Tool:** Boltzmann API `stability-binding-ddg`, doc_id `6b164fb8c6a4dbe3fbcf14ff`
- **Input:** VH chain (220 aa) + EGFR D1 (chain A) as 2-chain complex PDB
- **Scan:** 20 variants at VH positions 53 and 100 (CDR-L1 + CDR-H3)
- **Output:** `inputs/boltzmann_scan/output.csv`

| Statistic | Value |
|-----------|-------|
| Range | −0.797 to +0.992 kcal/mol |
| Mean | +0.175 kcal/mol |
| Best (most negative) | S53A+T100E: −0.797 |
| C225-H1 equivalent (S53T+T100D) | −0.304 |

## 4. Benchmark Comparison

Published values from Sellmann et al. Table 1 (benchmark/definitions/task_003_egfr_met_arm_optimization/reference.md). Computed values from Workflow A (StaB-ddG).

| Variant | Rosetta ΔΔGcalc (pub) | StaB-ddG ΔΔG (computed) | Δ (computed − Rosetta) | Assay ΔΔGexp (pub) |
|---------|----------------------:|------------------------:|-----------------------:|-------------------:|
| WT C225 | 0.0 | 0.0 | 0.0 | 0.0 |
| C225-L | −0.7 | +0.300 | +1.000 | Not quantifiable |
| C225-M | −0.7 | −1.038 | −0.338 | +1.36 |
| C225-H1 | −2.0 | −0.740 | +1.260 | −0.41 |
| C225-H2 | −0.2 | −1.988 | −1.788 | −0.20 |
| C225-H3 | −0.9 | +0.613 | +1.513 | −0.84 |
| C225-H | −3.2 | −1.831 | +1.369 | −1.75 |

**C225-M sign disagreement preserved:** Rosetta predicts −0.7 (stronger) while assay measures +1.36 (weaker). This is a source-reported discrepancy, not a computation error.

**C225-L:** assay not quantifiable in source; computed value is predictor output only.

## 5. Agreement Statistics (evaluator outputs)

Mask: 5 finite mutants (C225-M, H1, H2, H3, H). WT excluded (0 by definition). C225-L excluded (no assay value).

| Comparison | Pearson r | Spearman ρ | MAE (kcal/mol) | Sign agreement |
|------------|----------:|-----------:|---------------:|:--------------:|
| Computed vs Rosetta | 0.187 | −0.300 | 1.254 | 4/5 |
| Computed vs Assay | 0.031 | −0.200 | 1.210 | 3/5 |
| Rosetta vs Assay (source check) | 0.676 | — | — | — |

**Interpretation:** StaB-ddG shows weak rank correlation with both Rosetta and assay values on this 5-mutant panel. The source Rosetta values correlate better with assay (r=0.676) than StaB-ddG does. Small-panel uncertainty is high; these are evaluator outputs, not published correlation targets.

## 6. Design Improvement Observations

- The Boltzmann scan identified S53A+T100E (ΔΔG = −0.797) as the most favorable VH double mutant at the scanned positions, more favorable than the published C225-H1 (S53T+T100D, −0.304 in the scan).
- C225-H (triple mutant) retains the highest Fab ipTM (0.9655) among predicted structures, suggesting structural tolerance of the combined mutations.
- VL–EGFR contact counts vary (WT: 24, H1: 18, H: 41), indicating interface remodeling under mutation. The C225-H triple mutant shows the most extensive VL–EGFR contact expansion.
- These are EGFR-arm observations only. They do not establish MET binding, bispecific avidity, or cell selectivity.

## 7. Constraints and Limitations

- Rosetta ΔΔGcalc values were not recomputed (no Rosetta installation); published values are used as-is for comparison.
- Boltz-2 pairwise split means the VH–EGFR interface was not directly predicted; only VL–EGFR contacts are available from Workflow B.
- StaB-ddG sign convention discrepancy between local README and upstream docs is flagged; upstream convention (negative = stronger) adopted.
- C225-M predicted/measured sign disagreement is preserved per task instructions.
- C225-L assay value is not quantifiable in the source; no experimental comparison possible.
- One Boltz-2 job (C225-H, doc_id 6b16610729f8dfc6f002c9e5) was invalidated due to a corrupted VL sequence in the submission payload; corrected resubmission completed successfully.

## 8. Artifact Index

| File | Location |
|------|----------|
| predictions.csv | results/task_003_egfr_met_arm_optimization/RUN-20261203-001/predictions.csv |
| candidates.csv | results/task_003_egfr_met_arm_optimization/RUN-20261203-001/candidates.csv |
| mutation_map.json | results/task_003_egfr_met_arm_optimization/RUN-20261203-001/mutation_map.json |
| comparison.md | benchmark/evaluation/task_003_egfr_met_arm_optimization/RUN-20261203-001/comparison.md |
| workflow.md | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/workflow.md |
| resolved_config.json | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/resolved_config.json |
| benchmark_comparison.csv | benchmark/evaluation/task_003_egfr_met_arm_optimization/RUN-20261203-001/benchmark_comparison.csv |
| agreement_statistics.json | benchmark/evaluation/task_003_egfr_met_arm_optimization/RUN-20261203-001/agreement_statistics.json |
| metrics.csv | results/task_003_egfr_met_arm_optimization/RUN-20261203-001/metrics.csv |
| run_summary.json | results/task_003_egfr_met_arm_optimization/RUN-20261203-001/run_summary.json |
| provenance.json | results/task_003_egfr_met_arm_optimization/RUN-20261203-001/provenance.json |
| run.json | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/run.json |
| input_manifest.json | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/input_manifest.json |
| StaB-ddG panel output | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/inputs/stabddg/output/output.csv |
| Boltzmann scan output | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/inputs/boltzmann_scan/output.csv |
| Boltz-2 WT artifacts | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/inputs/boltz2_wt/ |
| Boltz-2 H1 artifacts | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/inputs/boltz2_h1/ |
| Boltz-2 H corrected artifacts | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/inputs/boltz2_h_corrected/ |
| Boltz-2 H invalid artifacts | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/inputs/boltz2_h_INVALID_malformed_VL/ |
| Run code | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/code/ |
| Run logs | runs/task_003_egfr_met_arm_optimization/RUN-20261203-001/logs/ |