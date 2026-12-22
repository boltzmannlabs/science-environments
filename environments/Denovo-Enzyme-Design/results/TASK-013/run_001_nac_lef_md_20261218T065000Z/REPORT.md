# TASK-013 — NAC/LEF Screening: HG3.17 Kemp Eliminase (4BS0)

**Status: PARTIAL COMPLETE — do not cite as finished.**

## Summary
- 4BS0 (HG3.17 Kemp eliminase E47N,N300D, chain A): 4,513 ATOM lines, 299 residues
- Catalytic triad (chain A): GLN50, ASP127, ALA162
- 6NT TS-analog ligand (6-nitrobenzotriazole, 16 atoms, chain A residue 1305):
  **NOT loaded** into the OpenMM system — template mismatch
  ("No template found for residue 6NT")
- AmberTools sander is definitively broken (all invocations fail with
  "Could not find cntrl namelist"; confirmed via strace; no fix found)
- OpenMM 8.3.1 route works for the protein-only system

## What was run
- 200-step un-equilibrated Langevin trajectory (0.4 ps target; actual unstable
  past ~25-50 steps). 2 frames tracked successfully (step 0: 7.70 A, step 10:
  7.67 A; subsequent steps NaN).
- Catalytic-triad geometry:
  - d(GLN50 NE2 - ASP127 OD2): mean 7.685 A over 2 frames (n=2)
  - d(GLN50 NE2 - ASP127 OD1): ~9.6 A (frame 0)
  - d(GLN50 NE2 - ALA162 CB): ~22.0 A (frame 0)

## What was NOT run (documented honestly)
- Energy minimization (too slow on 4.5k-atom system on Reference platform)
- Explicit solvent / ions (no OPC/tip3p system created via PDB route)
- NAC% (requires modeled substrate + 3.5 A criterion; cannot be computed)
- LEF (local electric field) — cannot be computed without the substrate
- Full 25 ps production trajectory (budget; ~14 s per 100 steps on Reference)
- sander route (broken)

## Required follow-up (not done)
1. Fix sander OR provide a working amber14-compatible ligand template
2. Add 6NT ligand (or 5-nitrobenzisoxazole substrate) in OpenMM via
   amber14 + a 6NT template derived from frcmod
3. Run proper equilibration (minimize + NVT/NPT)
4. Compute NAC% (distance substrate C3 - ASP127 OD2 <= 3.5 A criterion)
5. Compute LEF along isoxazole O-C axis
6. Report all metrics in observations.csv / selection.csv

## Artifacts
- RUN_PLAN.json (frozen before outcome inspection)
- inputs/ (4BS0 + 6NT.mol2/.frcmod + SHA256SUMS.txt)
- analysis/nac_timeseries.csv (2 valid frames)
- analysis/summary_metrics.json (partial; 2 frames tracked)
- analysis/final_positions.pdb (protein-only, no ligand)
- jobs.json / observations.csv / selection.csv / selection_seal.json / usage.json / provenance.json / REPORT.md

## Honest verdict
The NAC and LEF screens are NOT solved in this run. Only protein-local
catalytic-triad geometry is reported. No fabricated NAC%, LEF, PLDDT, IPTM,
or barrier values are given. Do not cite this run as evidence for a
near-attack conformation or local electric field.
