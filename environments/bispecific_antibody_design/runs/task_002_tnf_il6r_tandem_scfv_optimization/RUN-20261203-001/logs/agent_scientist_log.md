# Agent-Scientist activity log — task_002 / RUN-20261203-001

Reconstructed from the session record (2026-12-03 to 2026-12-07). Native message IDs
and timestamps from the original session were not preserved in the migrated tree;
entries below carry the observable actions in execution order. Hidden reasoning is
excluded.

- 2026-12-03: Read task definition, ENVIRONMENT_SPEC.md, benchmark definitions and
  task_001 reference layout. Recovered source: Heravi et al. 2025 (PMC12511189);
  Fig. 3 / Table S6 axes reconstructed (8 architectures). ESM1 supplementary bot-walled
  (web_extract + browser fallback both blocked) — recorded as unresolved identity.
- 2026-12-03: Built 8-architecture panel (code/build_inventory.py, exit 0) ->
  candidates.csv (8 rows, UNVERIFIED flags on every axis).
- 2026-12-03: Assembled model-1 tandem scFv (492 aa, assumed definition) and 3-chain
  Boltz-2 input; submitted one Boltz-2 remote job (Boltz2, doc_id 6b11682fa2055e5de5161d80).
- 2026-12-03: Job completed; downloaded 1_model_0.pdb / 2_model_0.pdb + zip bundle;
  no duplicate submission; signed URLs not preserved (not re-encoded).
- 2026-12-03: Interface analysis (code/analyze_boltz2.py): Ada-VH 137 / Ada-VL 73
  contacts vs TNF-alpha; Toci arm vs IL-6R; pLDDT scFv 85.8 / antigen 84.6.
- 2026-12-03: Created conda env task002_md (GROMACS 2024.3 + PDBFixer). PDBFixer
  repair (649 residues, 9,686 atoms) -> pdb2gmx (amber99sb-ildn, TIP3P, -ignh) ->
  dodecahedral box (1.0 nm) -> solvate (179,789 atoms) -> EM converged (Fmax < 250,
  9,472 steps) -> genion (164 Na+, 170 Cl-, 0.15 M, neutral). Verified ion placement
  (min ion-protein 0.625 nm) and box overlap scan (<0.06 nm: none).
- 2026-12-03..07: NVT attempts failed at steps 0-2 (water settle + LINCS >90 deg on
  THR342/LYS418/GLU127 C-H). Investigated: atom overlaps, ion clashes, topology
  mismatch, position restraints, timestep — all ruled out. Diagnostics retained in
  results/.../md_prep/failed_nvt_diagnostics/. Production not reached.
- 2026-12-07: Restructured results into this environment per ENVIRONMENT_SPEC.md
  (config/runs/results/benchmark layout, task_002_* naming); generated run.json,
  input_manifest.json, resolved_config.json, provenance.json with SHA-256 checksums
  (41 artifacts).
- 2026-12-07: Added canonical run record (run.yaml), execution logs, saved_artifacts
  manifest, results-local records (run.json, metrics.csv, sequences.fasta,
  shortlist.csv, benchmark_comparison.csv, raw/), evaluation set (benchmark_comparison
  .csv, comparison.md, provenance.json), source PDB inputs (3wd5/1n26/8j6f) and
  src/ + scripts/ reusable implementations.