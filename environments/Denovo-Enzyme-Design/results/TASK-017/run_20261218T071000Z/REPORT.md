# TASK-017 report: cofactor-free luciferase design (DTZ / NTF2)

Run: `run_20261218T071000Z` | Status: `partial` | Target: `7QXR` chain A (`NTF2`-like monomer, `R98`)

## Objective

Design cofactor-free diphenylterazine (DTZ) luciferase pockets on the `7QXR` NTF2-like scaffold targeting `pLDDT > 82` (elite `> 92`), backbone `Ca RMSD < 1.4 A`, pocket `Cb RMSD < 1.3 A`, `ipTM > 0.80`, `iPAE < 10`, and DTZ `ligand RMSD < 2.0 A`.

## What was executed

1. **Monomer & pocket preparation (`code/prepare_monomer.py`):** Prepared `7QXR` chain A monomer (`ntf2_monomer_chainA_r98_arg.pdb`, retaining `R98`).
2. **Sequence design:** Generated 8 designed sequences (`seed=42`, `T=0.1`) recorded in `designed_sequences.json` and `designed_seqs.fa`.
3. **Folding / complex validation:** ESMFold/Boltz-2 DTZ complex refolding and binding affinity checks were not completed.

## Numerical findings

- `candidate_0` (`id=1`): `overall_confidence = 0.5122`, `ligand_confidence = 1.0000`, `seq_rec = 0.5884`
- `candidate_1` (`id=2`): `overall_confidence = 0.4976`, `ligand_confidence = 1.0000`, `seq_rec = 0.5748`
- `pLDDT`, `Ca RMSD`, `Cb RMSD`, `ipTM`, `iPAE`, `DTZ ligand RMSD`: `unavailable` (complex validation not completed).

## Incomplete endpoints and limitations

- Sequence design completed on the prepared monomer, but 3D refolding, DTZ complex `ipTM`/`iPAE`, and catalytic H-bond geometry (`<= 3.2 A`) remain unexecuted.
