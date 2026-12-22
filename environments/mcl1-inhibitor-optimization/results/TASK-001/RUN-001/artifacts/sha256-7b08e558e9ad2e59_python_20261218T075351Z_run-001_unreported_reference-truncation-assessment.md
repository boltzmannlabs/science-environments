# Reference Molecule Truncation Assessment

## Original literature references

| ID | Name | Assay | Potency | Molecular weight | QED (RDKit) |
|---|---|---|---|---|---|
| R1 | S63845 | Kd | 0.19 nM | 829.3 Da | 0.102 |
| R2 | MIK665 / S64315 | IC50 | 1.81 nM | 875.4 Da | 0.100 |
| R3 | A-1210477 | Ki | 0.454 nM | 850.0 Da | not computed in this study |
| R4 | MIM1 | IC50 | 4700 nM | 347.4 Da | 0.589 |

All literature-scale references exceed the 500-Da drug-likeness gate
(R1/R2/R3 exceed it by ~200 Da). R4 MIM1 is the only reference that passes.
The truncation of R1 and R2 is a computational necessity, NOT a literature
compound.

## Truncation strategy (R1, R2)

- R1: dropped piperazine tail + phenyl CH2-pyrazole + CF3 group. The remaining
  core (benzothiophene-pyrazole-morpholine-imidazole fragment) is preserved.
  - Truncation SMILES: `Cc1c(Cl)cccc1-c1c(-c2ccc(F)o2)sc2ncnc(O[C@H](C)C(=O)O)c12`
  - New MW: 432.9 Da (pass), new QED: 0.443 (fail QED >= 0.5 gate), new LogP:
    ~5.6 (borderline)
- R2: analogous truncated core.
  - Truncation SMILES: `[H]c1ccc(-c2c(-c3ccc(F)cc3)sc3ncnc(O[C@H](C)C(=O)O)c23)c(C)c1Cl`
  - New MW: 442.9 Da (pass), new QED: 0.411 (fail QED gate), new LogP: ~5.98
    (fail LogP gate)

## Structural features preserved

### R1 (S63845 truncated)
- Preserved: benzothiophene-pyrazole fused system + phenolic oxygen
  substituent (catechol-type donor) + COOH (via the chiral propionic acid) +
  phenyl/pyridyl fragment.
- Lost: piperazine ring (basic sp2 N), 3-fluoropyridyl tail, CF3 group,
  piperazine morpholine-like side chain. These contribute binding-relevant
  polar/basic features.

### R2 (MIK665 truncated)
- Preserved: similar benzothiophene-pyrazole core + catechol + propionic
  acid on chiral chain.
- Lost: phenyl + piperazine-methoxy tail, phenyl ring/CF3 -like side chain,
  sulfone-morpholine tail.

## Potential pharmacophoric loss

1. **Polar anchors lost**: piperazine and morpholine tails provide H-bond
   acceptors and basic nitrogen interactions with the target. The catechol
   donor is preserved, but the basic-N side chain is not.
2. **Aromatic-systems preserved**: benzothiophene-pyrazole-catechol motif
   IS retained, so a portion of the hinge-binding pharmacophore is preserved.
3. **H-bond count reduced**: truncated R1 has HBA=6 (vs 16 for the original);
   truncated R2 has HBA=6 (vs 12). This loss is likely to reduce predicted
   affinity.
4. **Stereochemistry retained**: R1/R2 truncations preserve the stereocenter
   on the propionic acid side chain.

## What the truncation does NOT validate

- UNVERIFIED: that the truncated R1/R2 retain any activity against MCL1.
  Measured potency of the truncated forms is NOT reported in the literature.
- UNVERIFIED: that the preserved catechol/benzothiophene core is sufficient
  for target binding. This is an unverified assumption.
- UNVERIFIED: whether QED/MW gates are met by the truncated forms. They are,
  but QED is well below the 0.5 gate.

## Verdict

- Truncations are **structurally incomplete** but preservable as
  drug-like analogs for computational filtering.
- They should NOT be interpreted as literature-published inhibitors.
- They should NOT be assumed to retain potency of the parent literature
  compounds.
- Their potency must be measured experimentally before any conclusion is
  drawn about their activity.
