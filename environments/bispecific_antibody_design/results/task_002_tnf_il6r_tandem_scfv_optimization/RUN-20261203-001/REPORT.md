# REPORT — task_002_tnf_il6r_tandem_scfv_optimization / RUN-20261203-001

**Status: partial.** Design inventory, Boltz-2 complex modeling and static interface
analysis completed; MD equilibration failed; no trajectory or MM/GBSA numbers exist.

## What was calculated

1. **Eight-architecture panel** (Heravi et al. 2025, Fig. 3 / Table S6): 2 intra-scFv
   linkers x 2 His-tag positions x 2 VH/VL orders, inter-scFv linker fixed G4S.
   All eight identities retained in `candidates.csv`. **Eligibility caveat:** the
   supplementary ESM defining the exact model-#1 axes was inaccessible (bot wall), so
   model #1 was built under a declared assumption (Ada VH-(G4S)3-VL-His6-G4S-Toci
   VH-(G4S)3-VL-His6, 492 aa) and every axis is flagged UNVERIFIED in the CSV.

2. **Modeled complex (Boltz-2).** One remote job (doc_id 6b11682fa2055e5de5161d80)
   predicted the model-1 tandem scFv bound to TNF-alpha and to IL-6R. Both complexes
   are in `complexes/`. This is a *modeled state*, not an experimental structure.

3. **Interface assessment (static geometry).** Heavy-atom contacts < 4.5 A
   (`interface_analysis.json`): the Ada arm engages TNF-alpha through both VH (137)
   and VL (73) contacts; the Toci arm engages IL-6R (Toci_VL 52+, Toci_VH present);
   mean pLDDT of scFv 85.8, antigen 84.6. Both heads make target contact in the
   predicted geometry — architecture compatibility supported at the static-structure
   level only.

4. **MD preparation (completed).** PDBFixer-repaired complex (649 residues / 9,686
   atoms), amber99sb-ildn/TIP3P, dodecahedral box, 179,789 atoms, 164 Na+ / 170 Cl-
   at 0.15 M. Energy minimization converged (Fmax < 250 kJ/mol/nm).

## What failed and why

**NVT equilibration failed at steps 0-2** (LINCS): water molecules cannot be settled
and protein C-H bonds rotate > 90 deg from their constrained length. Investigated and
ruled out: box overlaps (none < 0.06 nm), ion-protein clashes (min distance 0.625 nm),
topology/coordinate mismatches (consistent after clean rebuild), position restraints
(fails without them), timestep (fails at 1 fs). Remaining hypothesis: local protein
geometry inherited from the Boltz-2 prediction is incompatible with constrained
bond lengths after velocity assignment. Full diagnostics: `md_prep/failed_nvt_diagnostics/`.
Consequently: **no RMSD, no Rg series, no MM/GBSA, no 100 ns production.**

## Benchmark comparison

Published model-1 values (source observations, not thresholds):
mean RMSD 0.73 nm; MM/GBSA binding energy -60 kcal/mol (Heravi et al. 2025).
This run produced no matched computed values, so every comparison row is
`NOT_COMPARABLE` — see `benchmark/evaluation/task_002_tnf_il6r_tandem_scfv_optimization/RUN-20261203-001/`.
The source atom selection and partner partition for the published numbers remain
unresolved, so even a successful rerun would need a qualified comparison.

## Evidence gaps

- Exact model-#1 definition (linker, tag position, VH/VL order) — unresolved.
- 1N26 chain/receptor context — not re-verified.
- RMSD fitting atoms, MM/GBSA partner grouping — unresolved (also unresolved in source).
- MD trajectory observables — absent (equilibration failure).