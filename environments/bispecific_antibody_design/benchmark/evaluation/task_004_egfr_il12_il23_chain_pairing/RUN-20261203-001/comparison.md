# Benchmark Comparison: TASK-004 — EGFR × IL-12/IL-23 CH1–Cκ

**Run ID:** RUN-20261203-001 | **Comparability:** NOT_COMPARABLE (Rosetta flex ddG / LC-MS labels unavailable)

## Published reference values (Barlow et al. 2025, MAbs)

| Metric | Value | Scope | Source |
|---|---|---|---|
| SID hbond/electrostatic Spearman ρ | −0.78 | SID panel (18,000 backrub steps) | Barlow 2025, Suppl. Fig. S4 |
| DID total Spearman ρ | −0.89 | DID panel (18,000 backrub steps) | Barlow 2025, Suppl. Fig. S7 |
| DID hbond/electrostatic Spearman ρ | −0.80 | DID panel (18,000 backrub steps) | Barlow 2025, Suppl. Fig. S7 |
| DID 1443/1993 Rosetta Heterodimerization Score (RHS) | ~−6 REU | Source assembly-energy gap | Barlow 2025, Fig. 1b |

## Computed values (structural metrics, this environment)

| Metric | Value | Scope |
|---|---|---|
| 9MFN (1443) interface CA<10Å | 228 | All, heavy–light |
| 9MI7 (1993) interface CA<10Å | 230 | All, heavy–light |
| 1FVD (WT) interface CA<10Å | 268 | All, heavy–light |
| 9MFN heavy RMSD vs 1FVD | 3.63 Å | CH1 region EU 115–185 |
| 9MI7 heavy RMSD vs 1FVD | 3.55 Å | CH1 region EU 115–185 |
| 9MFN min mutation-pair CA distance | 10.41 Å | EU147-178 (L interface) |
| 9MI7 min mutation-pair CA distance | 6.07 Å | EU128-124 (H interface) |

## Comparability assessment

- **MATCHED_PROTOCOL:** NOT ACHIEVED. LC-MS labels are not in this repo; Rosetta flex ddG is not available. Published Spearman ρ values cannot be reproduced.
- **RELATED_BASELINE:** Structural metrics (contacts, H-bonds, RMSD) are retained as supporting evidence; they are NOT comparable to flex ddG or RHS values.
- **NOT_COMPARABLE:** Published LC-MS pairwise-correlation metrics vs the new structural metrics — different methods and scopes.

## Structural-preservation check

- Variable frameworks/CDRs preserved in 9MFN/9MI7 (crystal structures).
- CH1–Cκ mutation placement preserved (verified against PDB titles and patent).
- Fc configuration: NOT modeled (Fab only).

## Notes

- The Barlow paper's LC-MS experiment outcomes (correct pairing rates) are NOT reproduced here.
- The Barlow paper's crystal structure RMSDs (0.45 Å for 1443, 0.43 Å for 1993 vs their own WT) are NOT reproduced here — 1FVD is a different Fab (anti-HER2), not panitumumab/ustekinumab. Our computed RMSD of 3.63/3.55 Å vs 1FVD reflects the variable-region difference.
