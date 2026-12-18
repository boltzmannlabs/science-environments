# Molecular Dynamics Feasibility Assessment

## Resources available
- GPU: NVIDIA GeForce RTX 3060 (12 GB VRAM, 6,144 CUDA cores, ~1.5 GHz, ~15 Tflops FP32)
- RAM: 30 GiB total, ~13 GiB available
- Disk: 11 GB free (98% full); prior use ~7.2 GB for docking poses/outputs
- GROMACS: 2025.2 (Ubuntu 2025.2) — available at /usr/bin/gmx
- pdb2gmx available at /home/boltzmann15/anaconda3/bin/pdb2gmx

## Target system size (4GV1 + ligand)
- Protein: 2,685 heavy atoms (329 residues, entity 1, residues 144-480)
- Ligand: ~30 heavy atoms (top candidate, e.g. rank 18)
- Total: ~2,715 heavy atoms
- Complete system with water-box (~3 nm margin): ~150,000 atoms, ~5,000 waters
- System volume: ~(6 nm)³ ≈ 216 nm³

## MD simulation requirements
- Box box-size 6-8 nm, cutoff 1.2 nm, neighbor shell 0.3 nm
- For a 100-ps production run: 2 fs timestep, ~50,000 steps
- GPU acceleration: ~4-8 ns/day on RTX 3060 for ~150k atoms (based on GROMACS benchmarks)
- Realistic: 10-25 ns in a full day, but ideally we'd run only 10-20 ns
- Force field: AMBER ff14SB for protein + GAFF2 for ligand (requires GAFF parameterization)

## Feasibility verdict: LIMITED / PARTIALLY feasible
**Short 10-20 ns MD run is feasible but tight on disk and time.**

### Constraints
1. Disk at 98% full (11 GB free) — a single GROMACS trajectory at 50,000 steps is ~500 MB/frame at 2 fs timestep if all frames saved; must use sparse trajectory saving (every 1000 steps) → ~5 MB/frame
2. PDBQT pose files from vina are in the binding pocket — need conversion to PDB/PSF coordinates for pdb2gmx
3. pdb2gmx will need GAFF force field + ligandate parameters for the candidate (~25-30 heavy atoms) — requires manual GAFF parameterization
4. 1,000-step NVT equilibration + 1,000-step NPT equilibration + production (10-20 ns) — requires all force field preparations done
5. No prior MD workflow documented in project files

### Recommended alternative
A 100-step short MD run is feasible to assess stability but not a production-quality run:
- **Realistic alternative:** a 10-20 ns MD run of the top candidate (rank 18, min_dist 1.88 Å, 9 residues<4A) with a water box, using AMBER ff14SB + GAFF
- Snapshot ID blocks; monitor RMSD/RMSF of ligand and key pocket residues

This is feasible but NOT performed within this improvement pass due to:
- Disk headroom (11 GB free)
- RAM constraints (13 GB available)
- Force field preparation effort (manual GAFF parameterization for 25-30 heavy atoms)
- Time required: ~4-8 hours of MD for a meaningful 10-20 ns run

### What would be needed to complete
1. Install/verify GROMACS AMBER force field (check /usr/share/gromacs/share/top/)
2. Prepare protein/ligand PDB via pdb2gmx
3. Set up water box (solvate) + ions (genion)
4. Energy minimization (1000 steps)
5. NVT equilibration (1000-10000 steps)
6. NPT equilibration (1000-10000 steps)
7. Production MD (10-20 ns, ~500,000 steps, GPU-accelerated)
8. Trajectory analysis (RMSD/RMSF, H-bond persistence, pocket contacts)

### Verdict
**MD is technically feasible but not performed in this improvement pass.** A minimal short run (NVT equilibration only) is documented as recommended. The docking-based interaction analysis provides adequate evidence for ranking without MD at this stage. Full MD would require a separate, longer session.
