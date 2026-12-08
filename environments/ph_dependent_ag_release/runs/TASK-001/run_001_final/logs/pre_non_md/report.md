# Resume audit and partial preparation report

Status: INCOMPLETE. No production trajectory, pH-specific conformational coordinate, basin, uncertainty or PMF was calculated. Root CSVs contain headers only because there are no simulation observations. No background production queue exists.

## What actually ran

The four original inputs and their run copies match the previously recorded SHA-256 hashes. All observed residue identities match the supplied parent sequence. The fixed sequences contain exactly L89 Q→H, L91 Y→H, H108 L→H, with coordinate numbering equal to one-based polymer numbering for observed residues.

The supplied parent has 423 observed residues and 3,110 heavy atoms. Every supplied atom was matched to the authoritative 4NYL H/L record at exactly the same coordinates. H135–141 (SSKSTSG) is internally missing. Observed fragment boundaries are H1–219 and L2–212; unobserved terminal tails were not added.

A PDBFixer 1.12.0 heavy-atom candidate was actually built using seed 73291. It contains 430 residues and 3,263 atoms, the fixed substitutions, repaired missing heavy atoms and terminal OXT atoms, and the seven-residue internal loop. Read-back checks verified the intended modeled sequence and all four disulfides. This is a modeled adaptation, not experimental coordinates.

Candidate QC verified continuous loop peptide bonds and found no gross bond-length flags under broad screening bounds. It detected an H135 N/O nonbonded contact of 1.175 Å. This candidate is NOT production ready. The observed parent backbone atoms were unchanged by this preparation. Full stereochemical validation remains undone.

A restrained static minimization was attempted with temporary fixed protonation and amber14-all.xml + implicit/gbn2.xml. It timed out after 300 s with no refined structure/energy result. No dynamics were integrated. That fixed-state implicit preparation attempt is NOT a replacement for the requested explicit-solvent constant-pH calculation.

## Provider and method blockers

Reviewed Boltzmann molecular-dynamics contracts expose standard OpenMM and GROMACS jobs, but no documented coupled constant-pH/GaMD controls, protonation/bias records or compatible reweighting path. This is a connector capability gap, not proof the underlying engines cannot support these methods. Two ToolUniverse searches returned information/analysis tools, not a verified matching execution service. No irrelevant simulation was submitted.

A Kabat antibody-numbering CSV was created from the exact supplied W1 H/L sequences. The Boltzmann upload returned UNKNOWN. Receipt status shows reservation d13df160ea0d4480beb369353bf3fd7e remains protected as upload outcome unresolved. No numbering job was submitted; no job ID exists. Do not retry the upload until its outcome is reconciled through the supported receipt mechanism.

The Miao Lab GaMD implementation documentation describes a harmonic boost potential and second-order cumulant reweighting. It does not by itself validate coupling to a constant-pH sampler. The earlier claimed CPHI-GAD implementation and random-Langevin-G-variable proposal were not verified and were not used. Multiplying historical protonation MC acceptance probabilities is not an established equilibrium PMF estimator. No invented coupling or reweighting is permitted.

## Restart gates

1. Reconcile the unresolved numbering-upload receipt without duplicating it; complete and verify antibody numbering and atom selections.
2. Resolve the modeled-loop clash and complete structural QC.
3. Obtain and verify an eligible maintained implementation/API for the coupled constant-pH/GaMD Hamiltonian and its estimator, including all necessary calibration parameters and state/bias logging. A standard MD executable or pH-labelled fixed-charge input does not meet this gate.
4. Freeze the complete physical, sampling and analysis protocol. Mandatory production is 4,000 ns in total, plus the task-required preparation/enhanced equilibration. No runtime estimate is justified before an actual pilot benchmark.
5. Prepare matched explicit-solvent systems; then run physical minimization, 1 ns NVT and 1 ns NPT, a titration/bias/runtime pilot, the full replicated production and conventional comparisons.

## Corrections to earlier updates

There was no verified running production queue. Earlier atom/residue counts and throughput estimates were unreliable. The original handwritten loop builder was not used. CUDA platform visibility was not a successful GPU dynamics test. No pH-dependent finding or PMF can be inferred from the present static preparation.

## Evidence and native artifacts

- Task contract: task_001_antibody_ph_dependent_conformational_landscape.md supplied by user.
- Authoritative structure: https://files.rcsb.org/download/4NYL.pdb (local inputs/4NYL_authoritative.pdb). Only structure records were retrieved, not case papers/results.
- GaMD implementation documentation: https://github.com/MiaoLab20/gamd-openmm (README inspected; no paper opened).
- Installed Boltzmann contract: boltzmann:tools references/modules/molecular-dynamics.md and references/modules/protein-toolbox.md.
- analysis/resume_audit/input_audit.json and residue_map.csv / atom_map.csv / authoritative_atom_comparison.csv / backbone_bonds.csv.
- prepared/pdbfixer_candidate/W1_repaired_heavy_atoms.pdb, preparation_log.json, candidate_qc.json, bond_geometry_qc.csv.
- Reproducible scripts: analysis/resume_input_audit.py, prepare_w1_candidate.py, qc_w1_candidate.py, refine_w1_candidate.py.

Original inputs were preserved. No expected outcomes, prior comparison reports or case papers were used.
