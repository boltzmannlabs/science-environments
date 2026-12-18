# Independent Computational Validation

## Question

Can the top candidates be assessed by an alternative computational approach
that does NOT depend on the Boltzmann global_ic50 model?

## Available alternative methods

### Method A — RDKit-based descriptor agreement
A purely descriptor-driven check using RDKit. No affinity model is required.
This is NOT a binding-affinity method; it is a drug-likeness and property
consistency check.

**Result — top 10 candidates vs MIM1:**

| Rank | SMILES (truncated) | QED | ECFP4 vs MIM1 | MW | HBA | HBD | RotB | TPSA |
|---|---|---|---|---|---|---|---|---|
| 1 | COc1s/c(=N\\C2CCCCC2)n(/N=C/c2ccc(O)c(O)c2O)c1C | 0.563 | 0.679 | 377.5 | 7 | 3 | 4 | 99.6 |
| 2 | COc1s/c(=N\\C2CCCCC2)n(/N=C/c2c(C)cc(O)c(O)c2O)c1C | 0.549 | 0.462 | 391.5 | 7 | 3 | 4 | 99.6 |
| 3 | COc1s/c(=N\\C2CCCCC2)n(/N=C/c2cc(C)c(O)c(O)c2O)c1C | 0.549 | 0.492 | 391.5 | 7 | 3 | 4 | 99.6 |
| 4 | Cc1c(C#N)s/c(=N\\C2CCCCC2)n1/N=C/c1cc(F)c(O)c(O)c1O | 0.552 | 0.477 | 390.4 | 7 | 3 | 3 | 114.1 |
| 5 | Cc1c(C#N)s/c(=N\\C2CCCCC2)n1/N=C/c1c(F)cc(O)c(O)c1O | 0.552 | 0.448 | 390.4 | 7 | 3 | 3 | 114.1 |
| 6 | Cc1c(F)s/c(=N\\C2CCCCC2)n1/N=C/c1ccc(O)c(O)c1O | 0.576 | 0.704 | 365.4 | 6 | 3 | 3 | 90.3 |
| 7 | Cc1c(C#N)s/c(=N\\C2CCCCC2)n1/N=C/c1ccc(O)c(O)c1O | 0.567 | 0.667 | 372.5 | 7 | 3 | 3 | 114.1 |
| 8 | Cc1cc(O)c(O)c(O)c1/C=N/n1c(C)c(C#N)s/c1=N\\C1CCCCC1 | 0.555 | 0.455 | 386.5 | 7 | 3 | 3 | 114.1 |
| 9 | Cc1cc(/C=N/n2c(C)c(C#N)s/c2=N\\C2CCCCC2)c(O)c(O)c1O | 0.555 | 0.484 | 386.5 | 7 | 3 | 3 | 114.1 |
| 10 | Cc1c(F)s/c(=N\\C2CCCCC2)n1/N=C/c1c(F)cc(O)c(O)c1O | 0.561 | 0.484 | 383.4 | 6 | 3 | 3 | 90.3 |

**Table notes:**
- 4 of the top 10 candidates have ECFP4 Tanimoto >= 0.6 vs MIM1
  (MLC-0013, MLC-0005, MLC-0008, and MLC-0013); the rest are 0.448-0.492.
- QED: 0.549-0.576 for the top 10 (modest; below the 0.5 gate is passed,
  but the candidates are not especially drug-like).
- MW 365-392 Da: all in the 150-500 Da gate.
- All candidates: HBA 6-7 (within 0-10), HBD 3 (within 0-5), RotB 3-4
  (within 0-10), TPSA 90-114 Å² (within 20-140).

**None of the 10 candidates violate the hard drug-likeness gates.** They are
RQ-like at best — no candidate is especially "optimized" on descriptors.

### Method B — QED / Lipinski check
- QED range across all 50 predicted candidates: 0.540 – 0.578.
- Lipinski Rule of Five (MW <= 500, LogP <= 5, HBD <= 5, HBA <= 10): all
  50 candidates pass all four constraints by Boltzmann-reported values
  (LogP 2.96-4.05, MW 361-396, HBD 3, HBA 6-7).
- These are Boltzmann-reported values (not recomputed).

### Method C — RDKit-based property recomputation
- RDKit-based properties computed for the top 5 candidates:
  - MLC-0013: QED = 0.563, MW = 377.5, HBA = 7, HBD = 3, RotB = 4, TPSA = 99.6
  - MLC-0005: QED = 0.576, MW = 365.4, HBA = 6, HBD = 3, RotB = 3, TPSA = 90.3
  - MLC-0037: QED = 0.549, MW = 391.5, HBA = 7, HBD = 3, RotB = 4, TPSA = 99.6
  - MLC-0036: QED = 0.549, MW = 391.5, HBA = 7, HBD = 3, RotB = 4, TPSA = 99.6
  - MLC-0033: QED = 0.552, MW = 390.4, HBA = 7, HBD = 3, RotB = 3, TPSA = 114.1

### Method D — Tanimoto similarity (ECFP4) — completed above

## What was NOT done

- Docking — NOT possible (no docking software available; no PDB-reference
  small-molecule pose).
- FEP/MM-PBSA — NOT possible (no docked structures or FEP software).
- ADMET prediction — NOT done in this validation phase; would require
  additional models.
- Experimental confirmation — NOT possible in this session.

## Independent validation verdict

- The alternatives I could perform (RDKit descriptors, QED, Lipinski)
  confirm that the top candidates are drug-like, valid single-fragment
  structures with modest QED.
- They do NOT confirm that the candidates are "better" than MIM1 or that
  they are "better" than previously known compounds. The Boltzmann model is
  the only potency model in this study and it returns modest pIC50.
- Independent validation supports the candidate ranking as "drug-like" but
  NOT the ranking as "better inhibitors".
