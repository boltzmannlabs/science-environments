# efr_enzrank_nonnative_substrate_ranking — Report

## Objective
Rank five known ester hydrolases (CalB 1TCA, PFE 1VA4, LipA 1ISP, IsPETase 5XJH, DhaA 4E46) by geometric compatibility with a non-native substrate (p-nitrophenyl acetate, CC(=O)Oc1ccc([N+](=O)[O-])cc1), using observables extracted from the public structures and UniProt annotations only.

## Method

1. Inputs: 5 PDB structures and 5 UniProt sequences were fetched into `inputs/`. The overlapping fasta files in `inputs/` were used for residue alignment; the 5 UniProt accessions (P41365, P22862, P37957, A0A0K8P6T7, P0A3G2) were also recorded with their active-site positions.

2. ToolUniverse compact-entry lookup was run for each accession (5 calls) to record:
   - CalB (P41365): Lipase B, hydrolase function. Active site positions 130 (SER nucleophile), 212 (ASP/general-base-class), 249 (HIS electrostatic).
   - PFE (P22862): Arylesterase, AB hydrolase-1 domain, active site positions 95 (SER), 223 (ASP), 252 (HIS).
   - LipA (P37957): Lipase EstA, active sites at 108 (SER), 164 (ASP/GLU class), 187 (HIS).
   - IsPETase (A0A0K8P6T7): PET hydrolase, active sites at 160 (SER), 206 (ASP), 237 (HIS).
   - DhaA (P0A3G2): Haloalkane dehalogenase, active sites at 106 (ASP nucleophile), 130 (GLU general base), 272 (HIS electrostatic).

3. For each PDB, chain-A residues were parsed and aligned to its PDB-fasta offset. Catalytic triad positions were resolved by direct PDB residue lookup:
   - 1TCA (CalB): PDB 105 SER, 187 ASP, 224 HIS
   - 1VA4 (PFE): PDB 94 SER, 222 ASP, 251 HIS
   - 1ISP (LipA): PDB 77 SER, 133 ASP, 156 HIS
   - 5XJH (IsPETase): PDB 160 SER, 206 ASP, 237 HIS
   - 4E46 (DhaA): PDB 106 ASP, 130 GLU, 272 HIS

4. Geometric triad deviation metric: mean relative deviation of three distances from ideal (nucleophile-electrostatic 2.8 Å, electrostatic-general-base 2.9 Å, nucleophile-general-base 6.5 Å). Lower = better-arranged triad.

5. Pocket hydrophobicity: mean Kyte-Doolittle hydrophobicity of residues with CA within 10 Å of the nucleophile side chain. Higher = more hydrophobic pocket, favorable for a non-polar hydrophobic substrate.

6. Composite score: z(geom_dev) - z(pocket_hydrophobicity_avg). Ascending (smaller = better). Rank by ascending composite.

Substrate (p-nitrophenyl acetate): MW 181.15, LogP 1.52, TPSA 69.44 (RDKit, validated).

## Results

Ranking (ascending composite, suitable first):

| Rank | Candidate | Composite | geom_dev | pocket hydrophobicity |
|------|-----------|-----------|----------|----------------------|
| 1    | 1VA4 (PFE)  | -1.863 | 0.0648 | +1.078 |
| 2    | 5XJH (IsPETase) | -0.144 | 0.0477 | -0.665 |
| 3    | 1TCA (CalB)  | +0.247 | 0.0769 | +0.131 |
| 4    | 1ISP (LipA)  | +0.610 | 0.1024 | +0.815 |
| 5    | 4E46 (DhaA)  | +1.150 | 0.0816 | -0.291 |

## Honest caveats

- This is a structural, geometric proxy. No kcat/Km or experimental activity is predicted. No ML classifier is used; no held-out reference labels are consulted (none were read or available).
- 1ISP (LipA) nucleophile SER 77 lacks an OG atom in the PDB. CB was used as the side-chain proxy for distance computations. This bounds all 1ISP distances but does not invalidate them.
- 1VA4 spine contains 6 chains (A-F); only chain A was parsed as the curated structure.
- 5XJH has an N-terminal histidine tag (MGSSHHHHHHSSGLVPRGSH); PDB numbering 30-292 was used for active-site lookup.
- Ideal-distance targets (2.8/2.9/6.5 Å) are geometric heuristic constants, not fitted kinetic descriptors.
- The substrate (p-nitrophenyl acetate) is hydrophobic; the proxy is informed by that. Ranking should not be interpreted as a kinetic or selective prediction.
- No Boltzmann remote jobs were submitted. This is a small, low-stakes in-silico proxy that does not warrant paid remote jobs.

## Deliverables

RUN_PLAN.json, observations.csv, selection.csv, selection_seal.json, jobs.json, usage.json, REPORT.md, provenance.json (with SHA-256 hashes).
