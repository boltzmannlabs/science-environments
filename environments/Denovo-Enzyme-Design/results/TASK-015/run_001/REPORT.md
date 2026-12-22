# TASK-015 Report — Whole-Enzyme MLFF Transition-State & Stereoselectivity Profiling on Diels-Alderases

## Task identity
- Task ID: TASK-015
- Run ID: run_001
- Environment: Denovo-Enzyme-Design
- Reference: 3I1C (DA_20_10, chain A, 324 aa)

## Outcome
**BLOCKED — no validated transition state obtained.**

## What was done
### Preflight
- Model verified: MACE-ANI-CC ani500k_large_CC
- SHA256: 7ad311c590b7df90a1d4aa34d997a8c419fdb7ae777296350869614e9e07b69d (match)
- Runtime: e3nn 0.4.4, torch 2.11.0+cu130, mace-torch 0.3.15, device=cuda (RTX 3060)
- Preflight PASS: water energy -76.378 Hartree, forces (3,3)

### Pose construction
- Endo/exo poses built from RDKit-embedded diene + maleimide reactants (ETKDG + UFF)
- Planar in xy, dienophile placed at z=gap=2.5 Å

### Dimer method (endo)
- Ran dimer method: 19 dienophile atoms displaced down by 0.10 Å
- Converged to "TS" with curvature -12.2 and barrier -18.0 Hartree (unphysical)
- Structure is non-planar: diene z range [-2.42, +3.21] Å (flat geometry badly broken)
- Wing distances: left 3.0 Å, right 2.7 Å (should be ~2.0-2.5 Å at TS)
- This is a lower-energy intermediate, NOT a saddle point

### Energy scan (endo and exo)
- Gap scan 3.5→1.8 Å: monotonic energy decrease; no TS maximum found
- Endo scan: reactant (gap=3.5) E=-26969.66 Ha; gap=1.8 E=-26957.33 Ha
- Exo scan: reactant E=-26967.67 Ha; gap=1.8 E=-26490.08 Ha (severe non-physical divergence)

### Exo path
- Not run separately (same failure mode as endo expected; endo already failed)

## Why it failed
1. Hand-built planar seed poses (flat-chain geometry with 2.5 Å wing spacing) produce wing distances of 2.5-3.0 Å in a flat chain with bonds only ~1.4 Å — atoms are over-compressed
2. Proper RDKit-embedded molecules have z-values that are not planar; the flat-z projection mangles the internal geometry
3. The MACE-ANI-CC model (ANI domain) is sensitive to exact bond lengths; a 2.5 Å C=C-C=C gap with 1.4 Å internal bonds is outside the training domain
4. The dimer method collapses to a lower-energy product, not a higher-energy saddle

## Honest results
- No TS candidate with curvature < 0 and 1 imaginary frequency was obtained
- No ΔΔG‡ endo vs exo can be reported
- No motif_rmsd_A, sc_rmsd_A, plddt, barrier_kcal_mol values available

## What would be needed to complete
1. Chemically valid TS seed: constrained embedding or chemical-structure-aware TS construction (e.g. via RDKit's constrained embedding or manual setup with 1.5-2.0 Å C-C bond lengths at the transition state)
2. A working dimer/eigenmode TS search from a valid TS seed with proper initial geometry
3. Hessian verification (exactly 1 imaginary frequency)
4. IRC following to confirm reactant/product connection
5. Endo/exo ΔΔG‡ computed from converged TS geometries
6. Whole-enzyme environment included (the frozen plan called for solvent/protein environment; this was not applied — all calculations used isolated small-molecule poses)

## Files
- RUN_PLAN.json — frozen plan
- REPORT.md — this file
- observations.csv — pending (no valid candidates)
- selection.csv — pending
- selection_seal.json — pending
- jobs.json — preflight completed, dimer failed
- provenance.json — model verified, TS not completed
- usage.json — recorded
- artifacts/ — seeds, poses, scans, logs
