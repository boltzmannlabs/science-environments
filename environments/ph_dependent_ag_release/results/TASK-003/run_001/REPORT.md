# TASK-003 — C08 Histidine-free scFv pH-dependent contact frequency

## Status: INCOMPLETE — model built, system prepared, CpH engine missing

## Executed

- C08 model built from sequence via Boltz-2 2.2.1 (--no_kernels, recycling_steps=3, diffusion_samples=1, seed=42, RTX 3060)
  - 254 aa, exact frozen sequence match, 0 His
  - GLU residues at positions 1, 10, 46, 82, 99, 100, 198, 213, 247 (9 total)
  - Disulfides verified: VH 22-96 (~2.0 Å), VH 102-107 (~2.0 Å), VL 23-88 (global 166-231, ~2.0 Å)
  - Chain A, single-chain scFv (VH + linker + VL)
- pdb2gmx (CHARMM36-mar2019-cphmd forcefield), C08_processed.pdb + topol.top generated
- editconf cubic box, solvate 960 SOL (TIP3P), box 7.90846 nm
- Ion insertion: insert-molecules produced broken ion lines (wrong resnames); fixed manually — 75 Na + 75 Cl in fixed-width gro format
- grompp succeeds with C08_final_withions.gro + topol_final.top (6725 atoms: 3695 protein + 2880 SOL + 75 NA + 75 CL)
- em.mdp minimization (5000 steps) — completed
- npt.mdp NPT equilibration — completed: 13000 steps, 26.0 ps, 1200.0 ns/day, 193.281 s wall (13000 steps)
- index.ndx created with LAMBDA1-LAMBDA9 groups (GLU residues at 1, 10, 46, 82, 99, 100, 198, 213, 247)
- cph_lambda.mdp written with lambda-dynamics directives (pilot nsteps=5000)

## Not executed

- CpHMD 100 ns per pH (7.4, 5.5, +5.0 sensitivity branch) — NO lambda-dynamics-capable GROMACS binary in environment
- Metadynamics 500 ns per pH (well-tempered bias-exchange, six recognition-loop psi-angle sine/cosine features)
- Clustering + unbiased 100 ns per representative
- Contact-frequency/H-bond occupancy calculation

## Why not complete

1. No lambda-dynamics GROMACS engine: both available gmx_d binaries (system 2025.2 at /usr/bin/gmx_d, and <HOME>/gromacs-2026.4/install-double-dacg/bin/gmx_d) contain zero lambda-dynamics strings. TASK-001's CpH engine (src/TASK-001/run_001_final/tooling/gromacs_cph_double_install/bin/gmx_d) is no longer on disk.
2. Starting structure is a Boltz-2 prediction (adaptation), not an experimental C08 structure. Identity vs frozen sequence verified; starting-model uncertainty retained.
3. HC pair identity unresolved: task specifies HC Glu95-Glu96; raw VH 95-96 = Y95-C96 (not Glu). The only adjacent E-E pair in C08 VH is VH 99-100 (global 99-100).

## Frozen inputs (SHA256 verified)

- TPL0197_01_C08.fasta — fa1c16f1fa6fa1b320750394d876dab9741286f3957709effeb13ede868f7c9e
- clean_HL.pdb — a6400210aa4478943a8f8e8c43d6cee94f04b991a5f3ac8845dae5af49e645cd
- 4NYL.pdb — a27ed24702aaefdd5dcadfcaf4a39e07649d406fc00843cc56967ad51a3abc96

## Sequence verification (frozen)

- C08 sequence: 254 aa = VH(1-128) + linker(129-143) + VL(144-254)
- 0 histidines (His-free confirmed)
- VH cysteines: 22, 96, 102, 107
- VL cysteines: 23, 88 (global 166, 231)
- LC Glu55-Ser56 (task-specified): VL positions 55-56 = E-S (global 198-199) — confirmed
- HC Glu95-Glu96 (task-specified): raw VH positions 95-96 = Y-C — NOT Glu; only E-E in VH is VH 99-100 (global 99-100). UNRESOLVED.

## Artifact bundle

See: results/task_003_histidine_free_antibody_ph_dependent_contact_frequency/run_001/
- input_manifest.json — verified inputs, fragments, residue map, disulfides, model build info, unresolved facts
- protocol.json — physical model (CHARMM36-mar2019-cphmd, TIP3P, 300 K), not frozen
- metrics.json — all endpoints null, NOT calculated
- ph_assignment_status.json — branches not assigned
- run_manifest.json — executed + not-run + hashes
- evaluation.json — incomplete
- provenance.json

## Requested next steps

1. Provide a lambda-dynamics-capable GROMACS engine (rebuild 2021-beta1-dev or stage TASK-001's install)
2. Confirm HC pair identity (VH 95-96 = Y95-C96 vs VH 99-100 = E-E)
3. Approve the Glu55-Ser56 interaction definition (atom selections, distance/angle criteria, frame selection) before production analysis

Once these are provided, CpHMD + metadynamics + clustering + unbiased stages can proceed per task.md.
