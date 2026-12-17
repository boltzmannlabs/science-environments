# Report - task_001 antibody pH-dependent conformational landscape

## Completion status: INCOMPLETE

Mandatory constant-pH/GaMD production was not executed because no validated coupled constant-pH + Gaussian-accelerated Hamiltonian is available in the installed toolchain. Proxy fixed-charge MD was run and analyzed, but cannot substitute for the required method.

## What was executed
- Input verification: 4NYL parent/engineered FASTA verified; engineered sequence = parent + exactly Q89H, Y91H (L), L108H (H).
- System preparation: matched explicit-solvent OPLS-AA/SPCE systems, 1.2 nm margin, solvated with `gmx solvate -cp`.
- Minimization converged for all four systems (PE ~ -1.16e6 kJ/mol, Fmax < 1000).
- Short fixed-charge 310 K MD at 0.2 ps output cadence: 105 / 41 / 104 / 104 frames for parent_ph6 / parent_ph8 / fixed_ph6 / fixed_ph8.
- CDR backbone RMSD and HCDR3-LCDR3 COM distances computed per frame after backbone alignment; 2D PMF grids built on frozen lattice (RMSD 0-8 A @0.5 A; distance 6-20 A @1 A), per-pH zero.

## Numerical findings (proxy trajectories)
- parent_ph6: RMSD 1.46 +/- 0.27 A; interloop distance 11.74 +/- 0.57 A (n=105)
- parent_ph8: RMSD 1.75 +/- 0.33 A; interloop distance 11.77 +/- 0.69 A (n=41)
- fixed_ph6: RMSD 1.98 +/- 0.31 A; interloop distance 12.17 +/- 0.30 A (n=104)
- fixed_ph8: RMSD 1.88 +/- 0.25 A; interloop distance 12.02 +/- 0.47 A (n=104)

## Key limitations
1. No constant-pH MD engine (stock GROMACS 2025.4; no `gmx_cphmd`; Amber has only `sander`/`cphstats`).
2. PLUMED 2.9.2 has no GaMD action; coupled reweighting impossible.
3. Prepared pH6/pH8 structures differ only in filename; residue-name maps identical - protonation not represented.
4. Sampling is ~20 ps per system (8 ps parent_ph8) instead of required 4x300 ns enhanced + 4x200 ns conventional.
5. CPU-only execution ~10 ns/day; GPU not usable by installed OpenCL GROMACS build.
6. Frames are correlated; SEM values are optimistic.
7. No bias/protonation histories exist; PMF is native histogram, not bias-reweighted.

## Deliverables
- coordinate_timeseries.csv, conformational_landscape.csv, basin_summary.csv, conventional_comparison.csv
- input_manifest.json, protocol.json, run_manifest.json, metrics.json, report.md
- native coordinates/topologies/trajectories/logs under runs/run_20261123T2112Z/sim/
