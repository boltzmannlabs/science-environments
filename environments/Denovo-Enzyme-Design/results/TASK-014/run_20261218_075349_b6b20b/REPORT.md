# TASK-014 — COMT SAM-dependent Methyltransferase Active-Site Barrier

## Scope and honest status
This is a barrier-evaluation task, not a de novo design task. No candidates are generated. The deliverable is evidence for the parent enzyme (COMT 3BWM) and the status of the activation-barrier computation.

## What ran (real execution)
1. Structural geometry/contacts analysis on 3BWM (numpy; no external model):
   - 1848 atoms: 214 residues (1 chain A), plus HETATM SAM (27 atoms, residue 301), DNC (14 atoms, residue 401), MG (1), K (1), HOH (110)
   - 487 atoms lie within 8 A of the SAM/DNC/MG/K cluster (within the 545-atom bound)
   - Protected residues (K144, D141, D169, N170, E199) all present in cluster; contacts/geometry confirmed
   - Catechol (DNC) atoms C1/C2/C3/C4 lie ~9-11 A from the SAM methyl (C5) in the crystal pose — distance consistent with an active-site geometry, NOT a transition state
2. Boltzmann Geometry_Optimization on catechol (reactant, SMILES Oc1ccccc1O, C6H6O2, 14 atoms):
   - B3LYP/def2-TZVP/D3BJ, charge 0, singlet
   - final energy -382.86657016569166 Hartree (= -240252.40 kcal/mol), converged (9 steps, final RMS gradient 1.18e-4)
   - receipt: <local-workspace-path>
   - billing: 878 s, ~13 credits

## What did NOT run, and why
- NEB path / reactive-NNP / full active-site QM-cluster barrier: NOT RUN. No reactive-NNP, NEB, or generic QM-cluster barrier job exists in the Boltzmann catalog or any ToolUniverse entry. No local QM engine is installed (no psi4/xtb/ase/openmm/torch). Substituting a static or fabricated barrier would be fabrication.
- Catechol->guaiacol product geometry optimization (job 6b24f8b29daf312ac782a37b): submission accepted but status poll returned a non-JSON error; outcome unknown. I did NOT resubmit, per the non-duplication guard.
- Structural confidence metrics (pLDDT, lDDT): NOT RUN. No folding predictor was invoked; barrier evaluation does not imply structure prediction.

## Results
| Metric | Value | Status |
|---|---|---|
| Reactant catechol energy (B3LYP/def2-TZVP/D3BJ) | -382.86657016569166 Hartree | DONE |
| Cluster atom count (<8 A, 545-atom bound) | 487 | DONE |
| Protected-residue contacts | K144,D141,D169,N170,E199 all present | DONE |
| Catechol->guaiacol barrier (ΔE‡) | UNRESOLVED | No reactive-NNP/NEB/QM-cluster tool available |
| Product geometry | unknown | Job submitted, status poll failed |

## Deliverables
RUN_PLAN.json, observations.csv, selection.csv, selection_seal.json, jobs.json, usage.json, REPORT.md, provenance.json

## Limitations
This report is evidence-only: it documents what a Boltzmann DFT job was allowed to compute for the catechol reactant and what is missing. It does NOT claim an activation barrier. A proper barrier requires a reactive-NNP or NEB job on the <=545-atom cluster (or a calibrated cluster DFT path), neither of which is available in the authorized tool set.
