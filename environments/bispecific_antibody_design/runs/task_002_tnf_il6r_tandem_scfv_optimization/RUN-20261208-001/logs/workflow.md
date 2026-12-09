# RUN-20261208-001 Workflow Plan — task_002_tnf_il6r_tandem_scfv_optimization

## Stage 1 dossier (complete)
- Targets: TNF-\u03b1 (homotrimer; 3WD5 chain A = soluble monomer in ASU; adalimumab binds one protomer) and IL-6R\u03b1 ECD (1N26 chain A; 8J6F chain I in tocilizumab complex).
- BisAb mechanism: tandem scFv, single chain. Code #1 = Met-AdaVL-(G4S)3-AdaVH-G4S-TociVH-(G2S)4-TociVL-His6 (489 aa; confirmed by Fig 1 + Fig S5 title + ESM Fig S1 legend).
- Governing bottlenecks: inter-arm G4S reach between AdaVH-C and TociVH-N (VH-VH junction); intra-arm linkers (G4S)3 / (G2S)4; simultaneous dual-antigen engagement without steric occlusion; ternary compatibility.
- Benchmark decomposition: Table S6 MM/GBSA per interface (VDW/ELE/GB/SA/Total); Fig 3 RMSD avg 0.73 nm, Rg 4.5\u21923.5 nm, RMSF bulk 0.1-0.2 nm + IL-6R 25-80 ~0.4 nm; Table S5 developability (Code #1); ELISA Kaff (experimental, separate class).

## Capability discovery (complete)
- C1 multichain prediction: Boltz-2 (base env, RTX 3090 shared w/ task_003); prior-run Boltz-2 binaries exist (wrong architecture \u2192 superseded).
- C2 template repacking/docking: local crystal templates 3WD5/8J6F/1N26 (rigid assembly path); HADDOCK not available locally (paper used HADDOCK web \u2192 RELATED_BASELINE tag).
- C3 interface energetics: gmx_MMPBSA + AmberTools (env task002_md2 building).
- C4 MD: GROMACS 2024.3 OpenCL (task002_md), GPU RTX 3090.
- C5 design: sequence-level architecture permutation only (arm sequences frozen by task constraints).
- C6 geometry/developability: Biopython (verified), freesasa/biotite (present in task002_md), pdbfixer (task002_md).

## Workflow plan
1. WF1 reference reconstruction: 8-code panel (DONE \u2192 panel_sequences.json, sequences.fasta, candidates.csv); architecture_inventory.md; Table S5 gap documented.
2. WF2 primary modeling (Code #1): ternary complex = rigid assembly of crystal binding modes (3WD5 AdaFab+TNF; 8J6F TociFab+IL-6R) joined at VH-VH G4S + intra-arm linkers modeled; clash minimization; then GROMACS OPLS-AA/SPC/310 K staged MD \u2192 100 ns production; RMSD/RMSF/Rg; gmx_MMPBSA per-interface.
3. WF3 orthogonal cross-validation: Boltz-2 ternary de novo prediction (GPU permitting) vs rigid assembly \u2192 interface RMSD/contact agreement; interface decomposition (BSA, H-bonds, salt bridges, clashes) with explicit conventions.
4. WF4 permitted extension: architecture-only variants (linker swaps/His-tag placement/domain-order permutations beyond the 8) scored identically against recalculated Code #1 control; zero-drift audit on frozen VH/VL domains.
5. WF5 developability: descriptors for all 8 codes vs Table S5; liabilities scan; whole-construct integrity checks.
6. Freeze \u2192 benchmark_comparison.csv (MATCHED_PROTOCOL / RELATED_BASELINE / NOT_COMPARABLE tags) \u2192 REPORT.md \u2192 provenance.json (SHA-256).

## Deviations & unresolved selections (predeclared)
- GROMACS 2024.3 instead of 2022.7 (closest available; version note only).
- SPC water instead of paper's "SPCE" (OPLS-AA standard pairing).
- Temperature 310 K (paper silent).
- MM/GBSA: gmx_MMPBSA, last 50 ns, 500 frames (paper silent on tool/frames).
- MD system: single ternary trajectory (Fig 3 shows one RMSD plot spanning BisAb+IL-6R+TNF-\u03b1; consistent with task "reference complex" singular).