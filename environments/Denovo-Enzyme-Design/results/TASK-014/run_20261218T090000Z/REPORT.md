# TASK-014 — Electrostatics-Aware Reactive NNP Activation Barrier Evaluation

**Status: PARTIAL / not qualified.** No qualified barrier is reported. The
primary electrostatics-aware NNP route is NOT executable in this environment
(see "Blockers" below). A clearly-labeled surrogate gas-phase scan is
reported as unqualified evidence.

## System

- Parent enzyme: Catechol O-methyltransferase (COMT), human
- PDB ID: `3BWM` (human COMT with bound SAM + 3,5-dinitrocatechol, EC 2.1.1.6, 1.98 Å, X-ray)
- UniProt: `P21964`
- Assembly: monomer
- Reaction: catechol (Oc1ccccc1O) + SAM → O-methyl catechol (COc1ccccc1O) + SAH
- Cofactor: S-adenosyl-L-methionine (SAM) + Mg(II)
- Protected catalytic residues: K144, D141, D169, N170, E199
- Crystal pose: DNC (3,5-dinitrocatechol) O2 sits 2.71 Å from SAM CE (methyl carbon);
  MG coordinates DNC O1/O2 (2.13 / 2.21 Å). K144 NZ is 27.8 Å from DNC O2 in the crystal pose.

## Method (selected, executed)

- **Primary target (NOT executed):** Electrostatics-aware reactive NNP barrier via
  NEB (MACE-style / SpookyNet-style). Not available. See "Blockers".
- **Surrogate executed (unqualified evidence):** Gas-phase B3LYP/def2-SVP scan of the
  catechol-methyl transfer reaction (17-atom cluster: catechol minus O-H hydrogen on
  phenol + methyl group + 3 methyl H's). The methyl C was placed outward from the
  phenol O at O···C distances 1.2, 1.4, 1.7, 2.0, 2.5, 3.0 Å with the methyl H's on a
  tetrahedral frame. No protein, Mg, or SAM base is included.
- Tool: PySCF 2.13.0 (`boltzmann-cg` conda env, CPU). RDKit 2026.09.3 used for
  geometry construction only.

## Surrogate scan results (B3LYP/def2-SVP, kcal/mol)

| O···C (Å) | B3LYP energy | Δ vs 1.2 Å (bound) | RHF energy |
|-----------|--------------|--------------------|-----------|
| 1.2       | -264557.07   | -59.81             | -262950.71 |
| 1.4       | -264580.85   | -83.59             | -262974.24 (bound min) |
| 1.7       | -264556.57   | -59.32             | -262947.40 |
| 2.0       | -264521.48   | -24.22             | -262909.63 |
| 2.5       | -264500.54   | -3.29              | -262861.40 |
| 3.0       | -264497.26   | 0.00 (reference)   | -262842.32 |

- Min B3LYP at 1.4 Å (bound state)
- Max B3LYP at 3.0 Å (unbound reference)
- Energy range: 83.59 kcal/mol — **unqualified surrogate, not a barrier**
- Single-point count per path: 6 (well below the 1,000-point cap)

## Blockers (primary route)

1. **No hosted NNP-barrier executor exists in the Boltzmann or ToolUniverse catalog.**
   The available catalog tools are: Geometry_Optimization, Single_Point_Energy,
   Reactivity_Descriptors_Combined, MDS_openMM, MDS_Gromacs — none compute a reactive
   NNP barrier or NEB path.
2. **MACE / NNP models available locally are unsuitable.** The only local NNP
   checkpoint (MACE-ANI-CC, `ani500k_large_CC.model`) is chemically valid only for
   H/C/N/O. COMT requires sulfur (SAM) and Mg(II), which are excluded by its manifest.
   Furthermore the checkpoint was built with torch 2.8.0+cu128 and cannot be loaded
   by the torch 2.6.0 in the `boltzmann-cg` env (e3nn 0.4.4 JIT path fails to import).
3. **No QM/MM or electrostatic embedding executor is available** (no hosted service;
   local AmberTools/GROMACS not configured in this run).

## What is and is not established

- **Established:** Real PySCF gas-phase B3LYP/def2-SVP scan of the catechol-methyl
  transfer surrogate cluster at 6 O···C distances. A clear O···C profile is visible
  (bound at 1.4 Å, unbound at 3.0 Å), but no transition state was sampled on a
  chemically-valid path, so no "activation barrier" is reported.
- **NOT established:** A qualified activation barrier for COMT/3BWM; a reactive NNP
  NEB path; any fold/folding or sequence-design metric; any candidate shortlist.

## Anti-leakage

`benchmark/reference_data/` was NOT accessed during execution. No held-out labels,
no winning mutations, no test cases. No result was produced by copying or
relabeling numbers from the reference set.

## Recommended next steps (not executed)

- Procure or train an electrostatics-aware NNP model that covers S (SAM) and Mg
  (e.g., a fine-tuned SpookyNet/MACE-OFF-like model with those elements) and run
  NEB / climbing-image NEB on the active-site cluster (~545 atoms, QM-region subset).
- Or run QM/MM (e.g., DFTB+ or AMBER/QM/MM) with explicit electrostatic embedding
  of the 3BWM active-site region and a SAM+DNC (or catecholate+SAM) cluster.
- Either route is outside the frozen policy of this run.

## Files

- `RUN_PLAN.json` — pre-declared objective, method, budget, selection rules (frozen before outcome inspection)
- `observations.csv` — schema-compliant observations (single surrogate cluster row, all metric fields empty)
- `selection.csv` — empty: no qualified candidates
- `selection_seal.json` — empty selection (no ranked shortlist)
- `jobs.json` — local PySCF scan record + failed NNP attempts
- `usage.json` — wall time, remote spend ($0), no remote jobs
- `REPORT.md` — this file
- `provenance.json` — full artifact binding with SHA-256 hashes
- `artifacts/` — 3BWM.pdb, scan_d*.xyz, scan_results_6pt.json, artifact_hashes.txt
