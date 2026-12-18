# TASK-004 - antibody pH-dependent protonation and local hydration energy

Run: run_001_server | Status: INCOMPLETE - production not executed | Date: 2026-12-17

## Objective (from task.md)

Calculate A01 His34 protonated-state probability and the mean local His34-water
nonbonded interaction energy for A01, D11 and the fixed D11-Y32S/Y49A variant
at both declared pHs (7.5 and 5.5), with matched analysis trajectories.

## What was verified / executed

1. Input verification: both input CIFs parsed with gemmi 0.7.5 (SHA-256 frozen).
   - 9HUO (A01, alpha-cobratoxin): chains A/B toxin, I/C light (131 aa, no His;
     pos 32=TYR seqid 32; pos 49=GLY seqid 49), M/D heavy (115 aa; His34 in
     heavy chain, prot pos 34 seqid 34, context Q31-I33-V34-H34-W35-Y36).
   - 9HUB (D11, alpha-bungarotoxin): chains X/Z toxin, I/B light (133 aa, no His;
     pos 32=TYR seqid 32; pos 49=GLY seqid 49), C/M heavy (119 aa; His181 in
     heavy chain, prot pos 37 seqid 181).
   - ROI light-chain His34 does NOT exist in either CIF. Staged identity map was wrong.
   - Heavy-chain His34 (A01 M/D) / His181 (D11 C/M) are the actual histidines in the
     first recognition loop.
2. PDB conversion via gemmi (remove_ligands_and_waters + remove_alternative_conformations
   + make_pdb_string): A01 -> 9380 atoms (after hydrogens); D11 -> 9639 atoms.
3. Missing sidechain atoms in terminal GLN/SER/HIS/ILE/ASP/ALA residues completed
   via Kabsch alignment to fully-formed reference residues (terminal-N H atoms
   excluded - addHydrogens handles them). Terminal OXT added to terminal residues.
4. Reference energies verified via ReferenceEnergyFinder (20,000 iterations,
   substeps=20, 300 K): HID [0.0, -101.17369430905549] kJ/mol;
   HIE [0.0, -89.81220672192933] kJ/mol.
5. ConstantPH object (OpenMM-CpH 1.0) constructed on the heavy-chain His34 ROI
   (4 His residues, 2 states each: HIP/HID); minimize + MC attempts verified
   end-to-end on a pilot (~0.56 s per 2 integration steps).

## Numerical findings

No production numbers. All endpoints (A01 His34 probability, local His34-water
energy, D11 and Y32S-only variant, acidic-minus-neutral contrasts) are listed
as null in metrics.json because production has not run.

## Resource / feasibility note

Measured ~0.56 s per 2 integration steps (~0.28 s per 4-fs step) on this host.
At 4 fs timestep, 100 ns = ~2.5e7 steps, ~80+ days per replicate. The task's
100 ns x 2 pH x 3 rep x 3 systems plan is not achievable on this host; a tightened
protocol or wait for host clearance is needed. Host is CPU-saturated (load 3.5-7).

## Incomplete endpoints

- A01 His34 protonated-state probability at pH 7.5 and 5.5 (primary) - NOT RUN
- D11 His181 protonated-state probability - NOT RUN
- Local His34/His181-water local interaction energy at both pHs (A01, D11) - NOT RUN
- D11-Y32S/Y49A variant - NOT CREATED (Y32S only; pos 32=TYR valid; pos 49=GLY, gate failure)
- Bias-exchange 500 ns exploration - NOT RUN
- 100 ns unbiased trajectories from representative structures - NOT RUN

## Resume path

Once ROI, variant and feasibility decisions are recorded:
1. Build Y32S-only variant (pos 32 TYR->SER on both chains I and B, 1 pH path)
2. Re-check host load
3. Build per-run PDB variants, freeze configs, record hashes
4. Run constant-pH titration (OpenMM-CpH 1.0) in background
5. Run analysis (protonation probabilities + local His34-water energies)
6. Write the final report.md and results/bundle
