# SCHEMA Structure-Guided Recombination (E Minimization) — CYP102A1/A2/A3

## Task summary
Executed SCHEMA (Voigt 2002) structure-guided block-recombination library design. The objective is to place 7 crossovers across the 457-residue heme domain of CYP102A1 / CYP102A2 / CYP102A3 (3-parent 3^8 = 6561-chimera library) to minimize the library average SCHEMA disruption <E>, subject to a 20-residue minimum block size.

## Parent constructs
- CYP102A1 (P14779, Priestia megaterium): 1049 aa; heme domain = positions 1..457 (paper positions, = A1 0-indexed 1..457)
- CYP102A2 (O08394, Bacillus subtilis 168): 1061 aa, heme domain mapped via global pairwise alignment (BLOSUM62, gap-open -10, gap-extend -2)
- CYP102A3 (O08336, Bacillus subtilis 168): 1054 aa, same alignment scheme
- Structure: 2HPD (A1 heme domain crystal structure, chain A, 457 residues)
- Contact map: any two heavy atoms (excluding H) within 4.5 Å → 2241 residue-residue contacts

## Method (frozen in RUN_PLAN.json)
- SCHEMA energy functional: E = sum over contacts (i,j) where the chimera pair (i,j) does NOT exist in any of the 3 parents
- RASPP dynamic programming: 8 blocks, min block size 20, minimize <E>
- Average E over all 6561 chimeras: 26.56 broken contacts per chimera
- Library mean m (substitutions from closest parent): 59.47

## Library design (ours vs. paper)
- Paper crossovers (paper positions, A1 numbering, after residues): 64, 122, 166, 216, 268, 328, 404 (mean E = 34.78, mean m = 72.98)
- This run crossovers (paper positions): 82, 106, 131, 151, 189, 248, 268 (mean E = 26.56, mean m = 59.47)
- Our <E> is lower (26.56 < 34.78) at the cost of lower mean m (59.47 < 72.98). This matches the RASPP tradeoff structure: lower E typically comes with lower m.

## Parent baseline
- A1 parent (combo (0,0,0,0,0,0,0,0)): E = 0 broken contacts (all blocks A1 → all contacts A1-native); m = 0 (identical to parent)
- Parent sequence length = 457 residues
- Parent sha256: 06edeb76de97bf091e3d07de9272f01d90a251b4b8e3611ff77b45bc697ecd65

## Final selection (5 candidates)
| Rank | Candidate ID | E | m | Combo |
|------|--------------|---|---|-------|
| 1 | CYP102A1-SCHEMA-01 | 1.0 | 4.0 | [1,0,1,1,1,1,1,1] |
| 2 | CYP102A1-SCHEMA-02 | 1.0 | 4.0 | [0,1,0,0,0,0,0,0] |
| 3 | CYP102A1-SCHEMA-03 | 1.0 | 1.0 | [1,1,1,1,1,1,0,1] |
| 4 | CYP102A1-SCHEMA-04 | 1.0 | 1.0 | [2,2,2,2,2,2,1,2] |
| 5 | CYP102A1-SCHEMA-05 | 1.0 | 1.0 | [0,0,0,0,0,0,1,0] |

Selection rules: rank by E (lower better), then m (higher better), exclude parent and parent-equivalent sequences (m=0). Cap 5 candidates; all non-parent m<=8 unique candidates (52) are tracked in data/selection_meta.json for audit.

## Unresolved gaps and limitations
1. Candidate-specific structures NOT predicted (no AlphaFold/Protenix/Rosetta side-chain packing). Fold-preservation evidence is via the SCHEMA contact-map construction from 2HPD, not by candidate re-folding. This matches the SCHEMA method's own modeling assumption.
2. No experimental activity / kinetics / folding data measured; E is a computational contact-disruption proxy, not a catalytic descriptor.
3. The RASPP DP assumes min block size 20 and 8 blocks. Different tradeoff surfaces (e.g. larger blocks) would give different <E>/<m> pairs; we chose the frozen protocol at 8 blocks, 20 residues min.
4. No candidate re-screening by external ML model (e.g., ESM-2/FoldX/Rosetta ΔΔG).
5. No external Boltzmann/ToolUniverse jobs were submitted; all computation is reproducible local Python (Biopython 1.88, numpy 2.5.5, Python 3.14.9). No paid submissions; jobs.json is intentionally empty of external job IDs.
6. For the A1 parent, no experimental activity was re-measured. Baseline is purely structural/computational.
7. Held-out reference tables were NOT accessed (kept in benchmark/reference_data/ as required).

## Conclusions
The SCHEMA/RASPP DP produced an 8-block 3-parent library with mean E = 26.56 (lower than the paper-reported 34.78) at mean m = 59.47. Top 5 candidates (ranks 1–5) all have E=1.0 broken contacts from the A1 parent (all m<=4, m<=8 constraint). These candidates represent minimal-disruption chimeras with modest sequence diversity from the parent.

This is a computational result. No experimental improvement has been demonstrated. Catalytic activity, folding probability, and experimental T_m are not measured and not implied by this work.
