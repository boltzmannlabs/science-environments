# Protein–Ligand Interaction Analysis

## Method

For each docked pose (51 poses), H-bond geometry was computed: ligand N/O atoms within 3.5 Å of protein N/O atoms. The best (shortest) contact per ligand atom is kept. No force-field interaction energies were computed.

## Summary of H-Bond Patterns

| Pose | Ligand Atom | Protein | Distance (Å) |
|------|------------|---------|--------------|
| pose_000 | — none — | — | — |
| pose_001 | — | — | — |
| pose_002 | C(O) | OG1(THR259) | 3.13 |
| pose_002 | N(O) | NZ(LYS302) | 3.38 |
| pose_006 | C(O) | O(PHE273) | 3.46 |
| pose_006 | O(O) | NH1(ARG233) | 3.31 |
| pose_008 | C(N) | O(PHE254) | 3.41 |
| pose_008 | O(O) | O(GLY257) | 2.89 |
| pose_009 | C(O) | OG1(THR301) | 3.47 |
| pose_009 | O(O) | O(GLY257) | 3.29 |
| pose_010 | C(O) | O(PHE273) | 3.39 |
| pose_010 | O(O) | OE1(GLN221) | 3.09 |
| pose_015 | C(O) | O(PHE254) | 3.39 |
| pose_015 | O(O) | OG1(THR259) | 3.02 |
| pose_016 | C(N) | O(THR301) | 3.37 |
| pose_016 | O(O) | O(GLY257) | 2.93 |
| pose_020 | — | — | — |
| pose_022 | C(N) | OE1(GLN221) | 3.21 |
| pose_022 | O(O) | OE1(GLN221) | 2.73 |
| pose_023 | N(N) | NZ(LYS302) | 3.08 |
| pose_023 | C(O) | O(PHE254) | 3.41 |
| pose_023 | O(O) | O(GLY257) | 2.69 |
| pose_026 | C(N) | O(ARG215) | 3.41 |
| pose_026 | O(O) | NH1(ARG215) | 3.33 |
| pose_027 | N(N) | OG1(THR266) | 3.12 |
| pose_027 | C(N) | O(PHE319) | 3.49 |
| pose_028 | C(N) | OE1(GLN221) | 3.44 |
| pose_028 | O(O) | OE1(GLN221) | 2.95 |
| pose_030 | C(O) | NZ(LYS302) | 3.37 |
| pose_030 | O(N) | O(GLY257) | 2.89 |
| pose_033 | C(N) | O(PHE318) | 3.41 |
| pose_033 | N(N) | O(ARG215) | 3.48 |
| pose_033 | O(O) | O(PHE318) | 2.86 |
| pose_034 | C(N) | O(PHE254) | 3.40 |
| pose_034 | O(O) | O(GLY257) | 2.76 |
| pose_036 | C(N) | O(PHE254) | 3.44 |
| pose_036 | O(O) | NZ(LYS302) | 2.80 |
| pose_050 (MIM1) | C(O) | NE2(GLN229) | 3.45 |

## Key Insights

- The binding-site residues involved: GLY257, GLN221, THR259, LYS302, PHE254, PHE273, PHE318, PHE319, ARG215, ARG233, GLY257 are the recurrent interaction partners.
- MIM1 forms a single H-bond (C(O) → NE2(GLN229)). 13 of 50 candidates form 0–3 H-bonds.
- The candidates with the most H-bonds (pose_023 and pose_033, 3 each) do NOT have the best docking scores — docking score is a composite of van der Waals + electrostatics + desolvation, not just H-bonds.
- H-bond distances range 2.69–3.49 Å, consistent with the 3.5 Å threshold.
- The docked site is near the BH3-binding cleft; the residues interacting with MIM1/candidates are in the MCL1 BH3-recognition region.

## Limitations

- H-bond geometry is computed from final poses; it does not include side-chain rotamer analysis.
- 3.5 Å is a geometric cut-off, not a force-field interaction criterion.
- The docking poses were generated in a 40×40×40 Å box centered on the BH3-peptide centroid (not the exact crystallographic binding pocket); this is larger than the recommended box and may include some suboptimal poses.
- The MCL1 chain in 2PQK is a truncated/crystallized form; the full-length MCL1 sequence has an intrinsically disordered region.

## Comparison with Boltzmann predictions

MIM1 (reference):
- Boltzmann: pIC50 5.328 (measured 4.7 µM IC50)
- Docking: -6.219 kcal/mol

The best docking candidates (MLC-0013, MLC-0029, MLC-0050, MLC-0033) all score better than MIM1 in docking, but do NOT show the same improvement in Boltzmann pIC50 (they are lower than MIM1's 5.328 reference).

See `updated_ranking.csv` for full details.
