# Non-MD continuation: alternative methods executed

Updated UTC: 2026-11-20T10:47:09.864568+00:00

Overall case status: INCOMPLETE. Current user-authorized scope: NON-MD ONLY, MD DEFERRED BY USER. No dynamics, pH-specific ensembles, PMF, basin populations or trajectory uncertainty were calculated. Root trajectory CSVs remain header-only.

## Alternatives that actually worked

1. ToolUniverse SAbDab_get_structure returned authoritative structure metadata for 4NYL and confirmed the supplied H/L Fab pairing and resolved CDR coordinates. Only structural metadata were used; no papers or earlier calculation results were read.
2. Installed AbNumber 0.4.4 and ANARCII 2.0.8 in a run-owned virtual environment using the existing compatible base scientific packages. Neither the base environment nor another SCI profile was modified. CPU-only numbering completed for both supplied parent and W1 full-polymer sequences. This did NOT repeat the unresolved Boltzmann upload.
3. Verified Kabat CDR definitions and mapped them to exact polymer/coordinate positions. The heavy edit H108 is in HCDR3, not HCDR2.
4. Executed a bounded 150-iteration-cap restrained Amber14-all vacuum minimization as a static preparation adaptation. Temporary fixed protonation was used only for this repair. It integrated zero MD steps. Its energies are diagnostic, not free energies or pH-preference scores.
5. Exercised and saved the framework alignment, CDR backbone RMSD and backbone COM-distance analysis for the actual static coordinates. A rigid-translation self-test verified the alignment implementation.

## Frozen prospective selections

Kabat CDR definitions; positions below are one-based full-polymer positions, not Kabat labels:

- HCDR2: H50–66
- HCDR3: H99–110
- LCDR1: L24–34
- LCDR2: L50–56
- LCDR3: L89–97

RMSD uses N/CA/C/O atoms across those five loops (224 atoms), after one least-squares fit of the joint VH/VL framework to the original parent reference (664 alignment atoms). All six CDRs, including HCDR1, are excluded from alignment. The loop distance uses the mass-weighted N/CA/C/O COM of HCDR3 and LCDR3. Exact keys, masses and frame definitions are in analysis/non_md/frozen_metric_selections.json. Physical production settings and the full grid remain unfrozen while MD is deferred.

## Static results: not pH effects

Parent backbone COM distance: 11.285000 Å.
Refined W1 candidate backbone COM distance: 11.293832 Å.
Refined W1 CDR RMSD against the parent after framework fitting: 0.113402 Å.

These are single-structure preparation diagnostics. Their differences reflect mutation/modeling/minimization choices, not an equilibrium pH response, and have no trajectory-derived uncertainty. No pH label is assigned to these results.

## Remaining structure warnings

The H135 N/O distance improved from the earlier 1.175 Å contact to 2.845 Å. No heavy-atom nonbonded pairs below 1.2 Å or broad heavy-bond-length flags remain under these limited screens. The four disulfides and modeled W1 sequence were verified again.

However, Cα chirality-sign flags remain at H137 and H139 in the rebuilt loop. Several loop peptide omega angles are non-trans/twisted; the existing parent also has an unusual L107–108 peptide, recorded separately rather than silently classified as a new defect. The 150-iteration cap does not establish minimizer convergence. Full MolProbity/stereochemical assessment and further loop repair are still required. This candidate is NOT simulation ready and is not a validated physical ensemble. All failed/flagged candidates are retained.

## Saved artifacts

- analysis/non_md/numbering_and_selections.json
- analysis/non_md/antibody_numbering.csv
- analysis/non_md/frozen_metric_selections.json
- analysis/non_md/static_geometry.csv
- analysis/non_md/static_qc_and_geometry.json
- analysis/non_md/prepared_bonds.csv and prepared_peptide_omega.csv
- prepared/static_alternative/W1_static_refined_heavy_atoms.pdb
- prepared/static_alternative/W1_static_refined_with_H.pdb
- prepared/static_alternative/static_repair_log.json and preparation_system.xml
- Reproducible scripts in analysis/: number_antibody_locally.py, static_repair_alternative.py, analyze_non_md.py

## Deferred and unresolved

MD and its related enhanced/conventional sampling, PMF and basin endpoints are deliberately deferred. The required validated coupled constant-pH/GaMD implementation remains to be resolved before future simulation. The old remote upload receipt remains unresolved but is no longer a blocker for local numbering. No remote numbering job or production queue exists.

Earlier checkpoint records are preserved in logs/pre_non_md/.

# Historical checkpoint (superseded where updated above)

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
