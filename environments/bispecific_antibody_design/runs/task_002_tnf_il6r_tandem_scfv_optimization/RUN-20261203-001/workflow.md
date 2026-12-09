# Workflow — task_002_tnf_il6r_tandem_scfv_optimization / RUN-20261203-001

Protocol actually executed (dates UTC 2026-12-03 to 2026-12-07):

1. **Design space.** Reconstructed the 8-architecture panel from Heravi et al. 2025
   (Appl Microbiol Biotechnol 109:217, PMC12511189; Fig. 3 + Supplementary Table S6):
   2 intra-scFv linkers ((G4S)3, (G2S)4) x 2 His-tag positions (N/C) x 2 VH/VL orders;
   inter-scFv linker fixed G4S. The supplementary ESM (exact model-#1 definition) is
   bot-walled and could not be retrieved; model #1 was built under a declared
   assumption: Ada VH-(G4S)3-VL-His6 -G4S- Toci VH-(G4S)3-VL-His6 (492 aa).
   Output: `architecture_inventory.md`, `candidates.csv` (results/).

2. **Structure prediction.** Assembled the 3-chain input (model-1 tandem scFv, TNF-alpha,
   IL-6R) and submitted one Boltz-2 job to the Boltzmann platform
   (job_name Boltz2, doc_id 6b11682fa2055e5de5161d80). Job completed remotely; both
   predicted complexes downloaded (no duplicate submissions; signed artifact URLs not
   preserved — see provenance). Output: `complexes/`.

3. **Interface analysis (static).** Heavy-atom contacts < 4.5 A via
   `code/analyze_boltz2.py`. Result: Ada-scFv engages TNF-alpha through both VH and VL
   (Ada_VH 137 / Ada_VL 73 contacts); Toci-scFv engages IL-6R (Toci_VL 52+ contacts).
   Output: `interface_analysis.json`.

4. **MD system preparation.** PDBFixer repair of the model-1 complex (649 residues,
   9,686 atoms; tags/linkers retained) -> GROMACS 2024.3 `pdb2gmx` (amber99sb-ildn,
   TIP3P, -ignh) -> dodecahedral box (1.0 nm) -> solvation (179,789 atoms) ->
   steepest-descent EM (converged Fmax < 250 kJ/mol/nm in 9,472 steps) -> `genion`
   (164 Na+, 170 Cl-, 0.15 M, net-neutral). Output: `md_prep/`.

5. **MD equilibration — FAILED.** NVT (`constraints = h-bonds`, LINCS, dt 1-2 fs,
   V-rescale 300 K, from EM or fresh velocities, with and without position restraints)
   fails at steps 0-2: "One or more water molecules can not be settled" plus LINCS
   bond rotations > 90 deg on protein C-H bonds (e.g. THR342, LYS418, GLU127, current
   length ~0.114-0.135 nm vs constrained 0.109 nm). Ruled out by checks: box atom
   overlaps (< 0.06 nm: none), ion-protein clashes (min 0.625 nm), topology/coordinate
   mismatches (counts consistent after clean rebuild). Remaining hypothesis: local
   protein geometry from the Boltz-2 prediction incompatible with the constraint set
   at these bond lengths. Production (100 ns) never started. Diagnostics retained in
   `md_prep/failed_nvt_diagnostics/`.

6. **Benchmark comparison.** No computed RMSD/MM-GBSA values exist, so comparison rows
   are `NOT_COMPARABLE` (published model-1 RMSD 0.73 nm and MM/GBSA -60 kcal/mol kept
   as source observations only). Output: `benchmark/evaluation/`.

GPU policy compliance: Boltz-2 ran remotely; all local GROMACS launches requested the
shared flock `bispecific_agent_scientist_runs/gpu_0.lock` (serialized with the
concurrent TASK-003 StabDDG job; no other task was terminated).