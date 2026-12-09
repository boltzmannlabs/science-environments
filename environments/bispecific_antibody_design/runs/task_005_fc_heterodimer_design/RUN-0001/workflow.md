# TASK-005 — Fc Heterodimer Design — Executed Protocol

## Metadata
- Task: TASK-005 (Fc heterodimer design)
- Run: RUN-0001
- Mode: Reference reconstruction + assembly-state geometry (no multistate design)

## Stages

### 1. Input verification
- Fetched 5 structures from RCSB: 1L6X (template), 5DJZ (7.8), 5DJ0 (11.2), 5DJY (20.8), 5DK0 (20.8.34).
- Verified chain maps, residue numbering, sequence content via Biopython.
- Computed SHA-256 checksums of each PDB (see inputs/sha256sums.txt).

### 2. Interface selection
- Identified the two longest chains in each design crystal as the two Fc CH3 domains.
- Interface residues: chainA residues in 340-412 window with any heavy atom within 8 A of any chainB atom.
- Actual interface sizes: 5DJZ=52, 5DJ0=51, 5DJY=49, 5DK0=52.
- Non-interface (crystallization/template-side) mutations excluded: 252-253 (MET/GLU or GLU/MET and ILE/ALA where present), not design mutations.

### 3. Interface RMSD
- Kabsch CA alignment per design (chainA CA -> chainB CA).
- Backbone heavy atoms (N, CA, C) of interface residues; mean/min/max reported per design.
- Results: 7.8: 0.409 (0.095-1.605); 11.2: 0.581 (0.079-1.687); 20.8: 0.324 (0.131-0.760); 20.8.34: 0.439 (0.030-1.483).
- These are structural self-consistency metrics of the crystal (AB complex), not design-vs-crystal recovery. The crystal structure IS the reference; the source's 0.24-0.33 A range measures the design model against the crystal.

### 4. Sidechain recovery (observed)
- Identified non-Ala/non-Gly interface mutations per design (chainA vs chainB).
- 7.8: 3 (pos 366 THR/VAL, 399 MET/ASP, 409 LYS/VAL); 11.2: 4 (349 SER/TYR, 357 GLU/ASP, 364 SER/GLN, 370 TYR/LYS); 20.8: 6 (349 TYR/SER, 357 ASP/GLU, 364 GLN/SER, 366 THR/VAL, 370 LYS/TYR, 409 LYS/VAL); 20.8.34: 6 (349 SER/TYR, 357 GLU/ASP, 364 SER/GLN, 366 MET/THR, 370 TYR/LYS, 409 VAL/LYS).
- Observed chi1/chi2 in crystal recorded. Model-side recovery is NOT computable — design models were not deposited in this run.

### 5. Assembly states (geometry)
- AB crystal observed: interface CA contacts 2496-2704 per design; 0 clashes (<3.8 A CA-CA) in AB crystal (observed).
- AA and BB homodimers: uncomputed. No Rosetta mpi_msd, no symmetry-mate docking available in this environment. Reported as "not computed".

## Excluded / not run
- Rosetta multistate design (mpi_msd) — not installed in this environment; not attempted.
- Assembly fitness (AB vs AA/BB) — uncomputed.
- Model-side sidechain recovery — unavailable without design models.
- Antibody design generation (new CH3 interfaces) — not performed; this run is reference reconstruction.
