# Stage 4 — Final results

## Top-10 shortlist (scaffold-diverse, Vina + QSPR ranked)

| Rank | ID | Vina best pose (kcal/mol) | NESSO affinity | SA (lower=more feasible) | QED | MW | LogP | TPSA | sim_vs_6SU |
|------|------|---------------------------|----------------|--------------------------|-----|----|------|------|--------------|
| 1 | CAND_003 | -6.564 | 1.243 | 1.80 | 0.688 | 295.3 | 3.97 | 38.3 | 0.235 |
| 2 | CAND_001 | -6.561 | 1.583 | 1.40 | 0.882 | 232.2 | 3.32 | 46.5 | 0.178 |
| 3 | CAND_009 | -6.384 | 1.080 | 1.75 | 0.757 | 226.3 | 4.31 | 9.2 | 0.125 |
| 4 | CAND_005 | -6.382 | 1.286 | 3.02 | 0.450 | 221.3 | 2.60 | 63.4 | 0.143 |
| 5 | CAND_012 | -6.360 | 1.703 | 2.05 | 0.773 | 214.2 | 0.82 | 94.9 | 0.137 |
| 6 | CAND_026 | -6.128 | 1.799 | 1.59 | 0.852 | 261.3 | 2.82 | 37.4 | 0.167 |
| 7 | CAND_016 | -5.997 | 1.970 | 2.56 | 0.613 | 158.2 | 1.68 | 41.8 | 0.106 |
| 8 | CAND_027 | -5.954 | 1.114 | 1.81 | 0.591 | 208.3 | 3.42 | 41.8 | 0.098 |
| 9 | CAND_008 | -5.906 | 1.480 | 2.51 | 0.559 | 214.2 | 0.94 | 44.0 | 0.146 |
| 10 | CAND_039 | -5.866 | 1.642 | 2.08 | 0.703 | 174.2 | 1.06 | 56.7 | 0.122 |

Control rows:
- CTRL_6SU (fragment 6SU anchor): Vina -5.590, NESSO 1.485, QED 0.780, SA 1.66 (co-crystal reference)
- CTRL_ASP (aspirin): Vina -5.115, NESSO 1.946, QED 0.550, SA 1.58
- CTRL_IBU (ibuprofen): Vina -5.078, NESSO 0.184, QED 0.775, SA 1.56
- CTRL_SURAMIN: Vina score 85.006 (invalid — suramin is too large; not meaningful)

## Key observations
- All top-10 candidates beat the 6SU anchor on Vina scoring (more negative score = stronger).
- Diversity: 10 unique Murcko scaffolds; no two top-10 candidates share a scaffold.
- Novelty vs 6SU: max sim = 0.235 (well below the 0.5 gate).
- ADME: MW 158–295 Da (all Lipinski-compliant), LogP 0.82–4.31, TPSA 9.2–94.9 Å².
- CAND_005 has highest SA (3.02 — more synthetically demanding, dense stereochemistry); CAND_012 has highest TPSA (94.9 Å²) — still within gate.
- Control suramin failed to dock meaningfully — flagged, not reported as a real result.

## Honest caveats
- 5RMC is engineered; binding site partially flexible; docking scores are heuristic estimates, not measured IC50.
- Vina scores cluster in the -4 to -7 kcal/mol range; score differences within this range are not statistically robust.
- QSPR/NESSO affinities are heuristic; no measured binding affinity. No interaction analysis was available (receptor prep warning).
- hERG/AMES/DILI risk not formally predicted; ADME gate is heuristic (MW/LogP/TPSA).
- PAINS: zero strong reactive alerts detected by heuristic scan; no formal PAINS substructure library used.
- Scaffold diversity verified by unique Murcko scaffold per top-10 entry; this is a heuristic novelty criterion.
- Chain B of 5RMC contains the bound fragment; box centered on fragment atoms only.

## Recommended next steps (not in scope of this run)
- Re-dock top-10 in 5RMC chain B (full 601-residue chain) with a refined box size and exhaustiveness.
- Explicit PAINS/ADMET/hERG/AMES/DILI prediction via a dedicated tool.
- MD-based pose stability check (e.g., GROMACS/OpenMM) and/or FEP for top-3.
- Purchasable analog search: map top-10 scaffolds to commercially available analogs (PubChem/ZINC).
