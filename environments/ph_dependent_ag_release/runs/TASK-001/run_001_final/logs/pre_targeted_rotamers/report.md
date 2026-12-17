# Structural repair and independent validation update

Updated UTC: 2026-11-20T11:39:55.587906+00:00

Overall original case: INCOMPLETE because MD and pH-dependent landscapes remain deferred by the user. Current non-MD result: TARGETED STRUCTURAL DEFECTS RESOLVED, WITH RESIDUAL QUALITY LIMITATIONS. No dynamics were integrated.

## Verified repairs

The two modeled C-alpha chirality-sign flags and the peptide-geometry blockers were removed by internal-coordinate rebuilding, followed by static relaxation and crystallographic geometry refinement. All three fixed substitutions, paired-chain identities, resolved fragment boundaries and four disulfides were checked. The latest candidate has 430 residues and 3,263 heavy atoms.

The final candidate is prepared/cctbx_refined/W1_geometry.pdb. Local verification is analysis/cctbx_structural_final/static_qc_and_geometry.json. These checks have zero C-alpha chirality flags, zero Ile/Thr C-beta sign flags, zero nonproline peptide deviations beyond 30 degrees, zero gross bond-length flags, and zero nonbonded heavy-atom overlaps below 1.2 A.

## Why the method changed

A direct torsion-restraint minimization temporarily removed the defects, but defects returned when those restraints were released; that attempt was not accepted. PeptideBuilder 1.1.0 + SciPy internal-coordinate closure then constructed L stereochemistry and closed the segments against existing anchors. An observed cis-proline at H156-H157 was preserved; forcing it trans made closure fail. The source L107-L108 cis-like non-proline junction was replaced by a modeled trans alternative. This is an explicit preparation adaptation, not an experimentally established correction. The original coordinates remain unchanged in inputs/.

Missing-loop and adapted-segment construction records: prepared/internal_coordinate_repair_v3/construction_log.json. Temporary fixed-state vacuum relaxation: prepared/internal_relaxed_v3/static_repair_log.json. CCTBX settings: analysis/cctbx_refinement.phil; native log: logs/cctbx_geometry_refinement.log. CCTBX completed its three minimization macrocycles and emitted a PDB, then its optional mmCIF/statistics export failed because standalone Probe was not registered with libtbx. The emitted PDB was not assumed valid: it was independently measured by a second successful Boltzmann MolProbity job.

## Independent MolProbity measurements

Both jobs completed and their downloaded native artifacts were inspected. Engine: CCTBX MolProbity command-line validators, cctbx-base 2025.11 / chem_data 2025.11. Measurement-only mode was used; no quality thresholds were invented and neither platform Success nor measured status means an automatic structural pass.

Metric | Before crystallographic refinement | After
--- | --- | ---
clashscore | 1.5499070055796653 | 2.9448233106013637
num_clashes | 10 | 19
ramachandran_outliers | 13 | 2
ramachandran_favored_percent | 92.72300469483568 | 96.0093896713615
rotamer_outliers | 17 | 18
cbeta_outliers | 3 | 0
cis_nonproline | 0 | 0
twisted_peptides | 0 | 0
bond_outliers | 0 | 0
angle_outliers | 38 | 0
cablam_outliers | 15 | 10

The targeted bond/angle, C-beta and peptide defects are zero in the independent final report. Ramachandran outliers decreased from 13 to 2. Rotamer outliers increased from 17 to 18 and clashes from 10 to 19, so not every quality dimension improved. Residual outliers remain explicit; no all-clear or production-ready claim is made. Reducing every prior-derived outlier to zero is not proof of experimental correctness.

Native before-QC job: Mol_Probity, 6b002a944eb6cc87f0e21f57.
Native after-QC job: Mol_Probity, 6b00303b4eb6cc87f0e22045.
Comparison: /home/<original-execution-host>/<SCI_PROFILES>/ph_dependent_ab/workspace/outputs/molprobity_repair_comparison.csv
Final native report: /home/<original-execution-host>/<SCI_PROFILES>/ph_dependent_ab/workspace/outputs/molprobity_6b00303b4eb6cc87f0e22045/candidate_summary.csv
Final native outliers: /home/<original-execution-host>/<SCI_PROFILES>/ph_dependent_ab/workspace/outputs/molprobity_6b00303b4eb6cc87f0e22045/validation_outliers.csv

## Static geometry, not a pH effect

Latest candidate CDR backbone RMSD to parent under the frozen joint framework fit: 0.340498 A. HCDR3-LCDR3 backbone COM distance: 11.471934 A. These changes reflect preparation/refinement, not sampled pH dependence. No pH-specific conformational PMF, basin population, trajectory statistic or uncertainty was calculated.

## Remaining before any future MD

Residual Ramachandran/side-chain/CaBLAM flags require review against source uncertainty, especially within CDRs; the full native outlier list is retained. Constant-pH/GaMD implementation, titration calibration, matched solvation, complete physical protocol and runtime validation remain unresolved or deferred. The old numbering upload was not repeated; local numbering is complete.

Reference-data manifests and licenses are under tooling/. Original inputs were not modified. No expected case outcomes or research papers were consulted. An intermediate relaxation output path was superseded during v3 execution; that limitation and the preserved/corrected locations are recorded in analysis/structural_repair_status.json.

Earlier status reports are archived in logs/pre_stereochemical_repair/.
