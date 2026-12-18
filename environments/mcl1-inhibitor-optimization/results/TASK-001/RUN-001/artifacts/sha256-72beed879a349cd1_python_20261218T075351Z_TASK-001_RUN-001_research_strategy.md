# Research Strategy — De Novo Lead Optimization for MCL1 Inhibitors

## Target
Human MCL1 (Q07820, 270 aa per UniProt; extracted sequence 350 chars in fasta wrapper).
Mcl-1 is an anti-apoptotic BCL-2 family protein; small-molecule inhibition is a
therapeutic strategy for cancer cell-survival pathway disruption.

## Reference molecules
| ID | Name | Assay | Potency | SMILES (ref) | MW | QED |
|---|---|---|---|---|---|---|
| R1 | S63845 | Kd | 0.19 nM | (large; see reference_molecules.csv) | 829.3 | 0.102 |
| R2 | MIK665/S64315 | IC50 | 1.81 nM | (large) | 875.4 | 0.100 |
| R3 | A-1210477 | Ki | 0.454 nM | (large) | 850.1 | 0.115 |
| R4 | MIM1 | IC50 | 4.7 µM | (small) | 347.4 | 0.589 |

R1/R2/R3 exceed the target drug-likeness threshold (MW≤500, LogP≤5, QED≥0.5).
To satisfy the drug-likeness gate, R1/R2 were reduced to drug-like truncations:
piperazine tail + phenyl-pyrazole CF3 + ether-morpholine were removed. R4 MIM1
is used unmodified.

## Pipeline
1. Parse + canonicalize references (RDKit).
2. Rule-based perturbation engine (scripts/perturb.py): aromatic substitution,
   aniline swaps, phenyl→pyridyl, purine/pyrazine preservation; identity excluded.
3. Compute descriptors (MW, LogP, HBD, HBA, RotB, TPSA, QED) and ECFP4 Tanimoto
   similarity vs each reference.
4. Filter: MW 150-500, LogP 0-5, HBD 0-5, HBA 0-10, RotB 0-10, TPSA 20-140 Å²,
   QED >= 0.5, similarity >= 0.4 vs the reference.
5. Rank by QED/similarity; select top 50 for Boltzmann global_ic50 prediction.
6. Submit prediction, download results, compare to measured reference pIC50.

## Key decision
The literature references (R1/R2/R3) are oversized by Boltzmann's drug-likeness
criteria; their truncated forms preserve the hinge motif (indole-2-carboxylic acid /
sulfonamide-like pharmacophores where applicable) and are used as the optimization
start points. R4 MIM1 is a small, drug-like first-generation compound; its variants
are mostly preserved.

## Outcomes expected
- >= 1,000 candidate variants evaluated (actual: 6,437 generated, 314 property-pass).
- 50 candidates predicted by Boltzmann global_ic50 (job 6b2240eae8c6aac9f117a78f).
- Honest reporting: Boltzmann predicts all 50 candidates are WORSE than the R4
  reference (ΔpIC50 negative), so the study does NOT establish meaningful
  improvement. See hypothesis_evaluation.md.
