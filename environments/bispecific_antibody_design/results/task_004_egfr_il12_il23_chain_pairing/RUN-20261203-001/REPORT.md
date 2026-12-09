# REPORT: TASK-004 — EGFR × IL-12/IL-23 CH1–Cκ Chain Pairing

**Run ID:** RUN-20261203-001 | **Status:** partial | **Timestamp:** 2026-12-03T13:09:54.351823+00:00

## Objective

Engineer orthogonal CH1–Cκ interfaces for an EGFR × IL-12/IL-23 bispecific; score intended and crossed heavy/light pairings; compare with source pairing measurements.

## Summary of outputs

- `pairing_states.csv` — declared states (SID/DID intended/crossed, mirrored)
- `component_mutation_maps.csv` — verified 1443 and 1993 mutation maps
- `candidates.csv` — 1443 (ADI-64596) and 1993 (ADI-64597) as candidates
- `metrics.csv` — structural interface metrics per structure
- `native_scores.csv` — structural interface metrics (native structural scores, not Rosetta scores)
- `provenance.json` — artifacts, checksums, input provenance

## Structural metrics (computed from crystal structures)

| Structure | Heavy residues | Light residues | CA<10Å total | CA<10Å CH1 (EU115-185) | H-bond hits (N/O<3.5Å) | H-bond pairs | Heavy RMSD vs 1FVD WT | Min mutation CA distance |
|---|---|---|---|---|---|---|---|---|
| 1FVD (WT, anti-HER2 4D5) | 223 | 214 | 268 | 122 | 2 | 2 | — | — |
| 9MFN (1443, ADI-64596) | 210 | 213 | 228 | 108 | 5 | 3 | 3.63 Å | 10.41 Å (EU147-178) |
| 9MI7 (1993, ADI-64597) | 213 | 212 | 230 | 109 | 5 | 3 | 3.55 Å | 6.07 Å (EU128-124) |

## Benchmark comparison (published vs computed)

| Metric | Published (Barlow 2025) | Computed here | Match? |
|---|---|---|---|
| SID hbond/electrostatic Spearman ρ | −0.78 (S4) | NOT COMPUTED | NOT_COMPARABLE |
| DID total Spearman ρ | −0.89 (S7) | NOT COMPUTED | NOT_COMPARABLE |
| DID hbond/electrostatic Spearman ρ | −0.80 (S7) | NOT COMPUTED | NOT_COMPARABLE |
| DID 1443/1993 RHS | ~−6 REU (Fig. 1b) | NOT COMPUTED | NOT_COMPARABLE |

## Mutation verification (structural)

- **Network 1443** (ADI-64596, 9MFN): H chain 145Q/147E/181E; L chain 129R/178R/180Q. Verified against PDB title and patent WO2022150787A2.
- **Network 1993** (ADI-64597, 9MI7): H chain 128R/147R; L chain 124E/133Q/178E. Verified against PDB title and patent.
- **Important note:** PDB serial numbering differs from EU numbering in the Barlow paper. The crystal structure titles report mutation positions according to the canonical IgG1 CH1/CL EU numbering; the PDB files carry the residue-type mutations but without explicit EU-annotation columns. Position verification is based on patent-guided EU positions and PDB residue-type checks at the corresponding PDB serials.

## Known limitations / gaps (not reproducing the source benchmark)

1. **Rosetta flex ddG scores are NOT computed.** Rosetta is unavailable; Boltzmann's stability-binding-ddg tool scores single-chain DDG (not CH1–Cκ interface pairing). No LC-MS labels are in this repository.
2. **The LC-MS experiment outcomes are NOT reproduced.** Paper-reported correct pairing rates (e.g., DID 1443/1993 = 100% LC-MS, CEX main peak = 88%) are retained as published reference values only.
3. **1FVD is anti-HER2 4D5 (WT Fab) — not the EGFR/IL-12/23 variable domains.** Interface metrics are structurally indicative but are NOT a benchmark-matched comparison against panitumumab/ustekinumab WT Fabs.
4. **RMSDs reported here are vs 1FVD (different variable regions), not vs the Barlow WT Fabs.** The paper-reported RMSDs (0.45 Å for 1443, 0.43 Å for 1993) are not reproduced because the WT structures of panitumumab/ustekinumab are not in the environment.
5. **The CH1 region EU 115–185 window is approximate** — actual CH1 boundary depends on the specific variable-domain insertion.
6. **No cross-arm (mispaired) structural scoring is computed** — the 1443/1993 crystal structures are each matched-pair Fabs, not mispaired constructs.

## Pairing states accounted for

`pairing_states.csv` lists SID and DID states including intended (A/A) and crossed (A/B) states and mirrored orientations. These are structural-state definitions only; scoring is NOT done.

## Bottom line

Inputs verified and structurally analyzed. Benchmark comparison is NOT MATCHED — the benchmark-relevant Rosetta flex ddG / RHS / LC-MS rank correlations are not computed and cannot be computed in this environment. Structural metrics (contacts, H-bonds, RMSD) are retained as supporting evidence, not as a replacement for flex ddG.
