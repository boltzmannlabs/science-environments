# Workflow: TASK-004 — EGFR × IL-12/IL-23 CH1–Cκ Pairing

**Run ID:** RUN-20261203-001
**Task:** TASK-004-egfr-il12-il23-chain-pairing
**Date:** 2026-12-03

## Executed protocol (what was done)

1. **Input verification** — Retrieved from RCSB:
   - 1FVD.pdb (anti-HER2 4D5 WT Fab, EU numbering) — WT reference used for comparison
   - 9MFN.pdb (ADI-64596 = Network 1443 CH1-Cκ set) — crystal structure, 2.35 Å
   - 9MI7.pdb (ADI-64597 = Network 1993 CH1-Cκ set) — crystal structure, 2.20 Å
   - Mutation maps confirmed against crystal structure titles and patent WO2022150787A2.

2. **Structural interface analysis** — For each structure and the WT reference:
   - Heavy–light CA-CA contacts (< 10 Å), total and CH1-region (EU 115–185)
   - Heavy–light N/O H-bond contacts (< 3.5 Å)
   - Heavy-chain backbone RMSD to 1FVD WT (shared EU 115–189 serials)
   - Mutation-pair distances

3. **Benchmark comparison** — Published Barlow et al. 2025 values retained; new structural metrics computed as proxy; NOT flex ddG.

## What was NOT done (and why)

- **Rosetta flex ddG scores** — Rosetta is not available in this environment. SID/DID LC-MS rank correlations (Spearman ρ = −0.78 SID, −0.89 DID total, −0.80 DID hbond) cannot be computed without score values and LC-MS labels.
- **LC-MS labels** — The source LC-MS correct-pairing rates (e.g., DID 1443/1993 = 100%) are experimental values from the paper, not in this repository. They are retained as published reference values, not reproduced.
- **Rosetta Heterodimerization Score (RHS)** — Not computable without Rosetta.
- **1FVD is anti-HER2** — Not the EGFR variable domain; it is a generic WT Fab reference for interface-comparison purposes (structurally indicative, not a benchmark-matched EGFR/IL12-23 comparison).

## Mutation set verification

| Network | Fab | Heavy-chain mutations (EU) | Light-chain mutations (EU) |
|---|---|---|---|
| 1443 | ADI-64596 / 9MFN | 145Q (Leu→Gln), 147E (Lys→Glu), 181E (Ser→Glu) | 129R (Thr→Arg), 178R (Thr→Arg), 180Q (Thr→Gln) |
| 1993 | ADI-64597 / 9MI7 | 128R (Leu→Arg), 147R (Lys→Arg) | 124E (Gln→Glu), 133Q (Val→Gln), 178E (Thr→Glu) |

## Structural RMSD note

9MFN heavy chain RMSD vs 1FVD (different variable region, anti-HER2 vs anti-EGFR) = 3.63 Å;
9MI7 heavy chain RMSD vs 1FVD = 3.55 Å. NOT the paper-reported RMSDs (0.45 Å and 0.43 Å vs their own WT), which were computed against panitumumab/ustekinumab WT structures not present in this repo.

## Status

**partial** — structural analysis complete; Rosetta-dependent scores (RHS, flex ddG, Spearman ρ) NOT computed.
