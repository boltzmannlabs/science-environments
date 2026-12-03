# run_004_diffab_legacy_4907b555ae5a — DiffAb all-CDR codesign with parent-faithful assembly and local Boltz-2 matched evaluation

## Method
1. Frozen-input verification (S00): study parent scFv (cbdb24aa...), target pdl1.pdb chain A (d7351a44...), run_003 placed complex (59caf0aa...078b; 5X8M durvalumab pose donor, h5_coordinates_used=false), reused H5 reconstruction control json (29361f5c...). H5 coordinates excluded from generation.
2. Generation (S01R3): DiffAb codesign_multicdrs on the placed complex — all six CDRs jointly resampled (structure+sequence), 16 samples, seed 20261123. (Hosted agcdr_diff+AntiBMPNN blocked by unobtainable upload approval; declared local same-operation alternative.)
3. Assembly (S02R3): parent-faithful — DiffAb's Chothia convention edits VL33/56 outside the frozen study windows and trims terminal K107; all protected positions restored to the authoritative parent with per-candidate lineage (35 restorations). Raw outputs unchanged.
4. Integrity gate (S03): hard E1 gates — 0 framework edits outside H1 26-33/H2 51-58/H3 97-109/L1 27-32/L2 50-55/L3 89-97; linker byte-exact; CDR lengths [8,8,13,6,6,9]; liability scan reporting-only. 16/16 pass (first failed attempt retained).
5. Evaluation (S04R): Boltz-2 2.2.1 local, matched single-sequence (msa empty), split A/B/C, seed 37, recycling 3, sampling 200; 16 candidates + parent control (declared negative). 17/17 verified outputs.
6. Metrics (S05): frozen P-A deterministic calculators (freesasa + Biopython NeighborSearch; contact 4.5 A, H-bond D-A<=3.5 A angle>=90, clash overlap>=1.0 A; epitope A37/39/40/41/96/98) + per-CDR pLDDT + CDR identity vs H5 comparator. IS explicitly unavailable.
7. Bundle (S06): pdl1_results/ five files.

## Controls
- Parent control (declared negative): unedited parent must not show requested-epitope engagement — observed contacts only A41/A96/A98 via VH, ipTM 0.6644.
- H5 reconstruction: REUSED protocol P1 result (2.05 A vs 35TL); not regenerated; H5-only scope.

## Selection
Frozen local screen: ipTM>=0.75, hotspots>=3/5, clash<1.5 A -> 4/16 eligible.
