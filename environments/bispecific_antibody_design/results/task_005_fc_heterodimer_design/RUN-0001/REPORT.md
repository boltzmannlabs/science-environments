# TASK-005 — Fc Heterodimer Design — Run Report

## Scope

Reference reconstruction and assembly-geometry assessment of the four mapped Fc heterodimer designs (7.8, 11.2, 20.8, 20.8.34) from Leaver-Fay et al. (2016). This is a structural/interface analysis — it does NOT reproduce the source's Rosetta mpi_msd multistate design or assembly-preference energy gaps.

## What was computed

- Input verification: 5 crystal PDBs fetched from RCSB; SHA-256 checksums recorded; chain maps preserved.
- Interface definition: any chainA residue (340-412 window) with any heavy atom within 8 A of any chainB atom.
- Interface RMSD: Kabsch CA alignment per design; backbone heavy atoms (N, CA, C) of interface residues.
  - 7.8 (5DJZ): 0.409 A mean (0.095-1.605 A range) — 52 interface residues
  - 11.2 (5DJ0): 0.581 A mean (0.079-1.687 A range) — 51 interface residues
  - 20.8 (5DJY): 0.324 A mean (0.131-0.760 A range) — 49 interface residues
  - 20.8.34 (5DK0): 0.439 A mean (0.030-1.483 A range) — 52 interface residues
- Sidechain mutations: non-Ala/non-Gly interface mutations recorded with observed chi1/chi2.
  - 7.8: 3 (366 THR/VAL, 399 MET/ASP, 409 LYS/VAL)
  - 11.2: 4 (349 SER/TYR, 357 GLU/ASP, 364 SER/GLN, 370 TYR/LYS)
  - 20.8: 6 (349 TYR/SER, 357 ASP/GLU, 364 GLN/SER, 366 THR/VAL, 370 LYS/TYR, 409 LYS/VAL)
  - 20.8.34: 6 (349 SER/TYR, 357 GLU/ASP, 364 SER/GLN, 366 MET/THR, 370 TYR/LYS, 409 VAL/LYS)
  - Non-interface mutations excluded: 252 (MET/GLU or GLU/MET), 253 (ILE/ALA) where present — these are crystallization/template-side differences, not CH3 design mutations.
- Assembly state (AB, observed): interface CA contacts and clash check recorded per design. Zero CA-CA clashes <3.8 A in AB crystal (observed).
- Source-reference metric anchors recorded: interface RMSD range 0.24-0.33 A (source, design-vs-crystal); mean 0.27 A; 14/20 non-Ala/non-Gly sidechains within 20 deg chi1/chi2 (nine-structure source set).

## What was NOT computed (and why)

- **Assembly preference (AB vs AA/BB)**: NOT computed. The source paper uses Rosetta mpi_msd with a negative-state repertoire (NSR). Rosetta is not installed in this environment, and no multistate design runs exist here. Symmetry-mate AA and BB structures were not docked. AB-only observations are recorded in `assembly_states.csv`; AA and BB rows are marked "not computed".
- **Model-vs-crystal sidechain recovery**: NOT computed. The published recovery metric compares the design model (computational) to the crystal. No design models were deposited in this run. Observed chi1/chi2 in the crystal are recorded; recovery vs model is unavailable.
- **Interface RMSD (design-vs-crystal)**: NOT computed in the source definition. The reported RMSD here is the AB crystal's own structural self-consistency (chainA vs chainB, Kabsch CA alignment). The source's 0.24-0.33 A range measures design-model vs crystal, which we cannot reproduce.

## Comparison vs published metrics

| Metric | Source | This run (crystal self-consistency) | Eligible population |
|---|---|---|---|
| Interface RMSD range | 0.24-0.33 A | 0.324-0.581 A (mean/max) | 4 crystal structures, Kabsch CA + heavy atoms |
| Interface RMSD mean | 0.27 A | 0.438 A (mean of per-design means) | Same — not directly comparable to design-vs-crystal |
| Sidechain recovery | 14/20 within 20 deg | Unavailable (no model-side data) | 9-structure source set, not 4-structure subset |
| Boltz2 model-vs-crystal interface RMSD | — | 20.7-61.3 A (mean, 3 designs) | Boltz2 sequence-based prediction vs observed crystal AB interface |

These are NOT MATCHED_PROTOCOL comparisons. They are related endpoints only — both report AB-crystal self-consistent structures but with different methods and atoms.

## Boltz2 heterodimer prediction (negative result)

Three Boltz-2 sequence-based heterodimer predictions were submitted (20.8.34, 11.2, 20.8) using the full CH3-domain sequences from the crystal structures. All three predictions failed to reproduce the crystal heterodimer interface:

- 20.8.34 (5DK0): model-vs-crystal interface RMSD 20.7 A (51 residues)
- 11.2 (5DJ0): model-vs-crystal interface RMSD 61.3 A (49 residues)
- 20.8 (5DJY): model-vs-crystal interface RMSD 35.3 A (49 residues)

Boltz-2 predicts a different fold or orientation for these CH3 heterodimers from sequence alone. The min inter-chain CA distance in the Boltz2 models (6.1 A) matches the crystal (6.0 A), indicating the chains ARE in contact — but the interface geometry is completely different. This is a genuine negative result: sequence-based structure prediction cannot reproduce these designed Fc heterodimer interfaces.

Boltz2 jobs: doc_ids 6b163f4c53fd646b9b79fc89, 6b16418ec6a4dbe3fbcf1101, 6b16442a0ad16cc086cefa21. Model PDBs saved in results/; sequences in boltz2_sequences.json.

## Remaining evidence gaps

- AA/BB competitor assembly preference requires a working Rosetta mpi_msd or a validated symmetry-mate redocking pipeline.
- Sidechain recovery vs model requires the source design models (not deposited in this run).
- This run does NOT reproduce the published 0.24-0.33 A interface RMSD; it is an AB-crystal self-consistency measure.

## Inputs / reproducibility

- 5 PDB files checksummed (SHA-256 recorded).
- `config/.../RUN-0001.json` holds resolved settings.
- `runs/.../RUN-0001/` records workflow, input manifest, resolved config, code, logs.
- `results/.../RUN-0001/` contains produced artifacts.
