# Independent targeted-repair validation recovered

The user supplied job ID 6b003d6f8113790ff9a8bdd2. Boltzmann status confirmed terminal Success, and the downloaded native manifest input_path exactly matched the prior uploaded W1_targeted_rotamers.pdb. The local input hash also matched the original upload record. No resubmission was made. The earlier timeout was an ambiguous submission response, not a failed calculation.

Native artifacts contained one measured candidate and zero invalid candidates. Compared with the preceding CCTBX structure, rotamer outliers decreased from 18 to 3, but reported clashes increased from 19 to 28 (new clashscore 4.3397396156230625). Ramachandran outliers remain 2 and CaBLAM outliers remain 10. C-beta, bond, angle, cis-nonproline and twisted-peptide outlier counts are all zero. The new model is not automatically promoted: local heavy-atom packing guards failed to prevent an increase in hydrogen-aware all-atom clashes. No MD or pH-dependent landscapes were calculated.

Native summary: /home/<original-execution-host>/<SCI_PROFILES>/ph_dependent_ab/workspace/outputs/molprobity_6b003d6f8113790ff9a8bdd2/candidate_summary.csv
Native outliers: /home/<original-execution-host>/<SCI_PROFILES>/ph_dependent_ab/workspace/outputs/molprobity_6b003d6f8113790ff9a8bdd2/validation_outliers.csv
Verified reconciliation and before/after measurements: /home/<original-execution-host>/<SCI_PROFILES>/ph_dependent_ab/workspace/outputs/molprobity_6b003d6f8113790ff9a8bdd2/reconciliation.json

The following checkpoint is preserved as historical provenance. Its unknown-submission statements are superseded by the completed, verified job above.

# Targeted sidechain repair checkpoint (historical)

The latest executed non-MD preparation branch is prepared/targeted_rotamers/W1_targeted_rotamers.pdb. It is PROVISIONAL, not promoted for production. Original sources and preceding candidates were preserved. See analysis/residual_review/targeted_checkpoint.json for the timestamp, methods, local QC, submission provenance and hashes.

Local CCTBX rotamer outliers decreased from 18 to 3 using named-library chi rotations with fixed backbone and unchanged heavy-atom packing guards. Remaining rotamer outliers: H18 LEU, L124 GLN and L171 SER. No acceptable alternative was found within the declared two-pass library budget; this is not proof that further repair is impossible.

Both Ramachandran outliers, H63 SER (HCDR2) and H197 THR (constant region), were already outliers in the supplied parent. They were documented, not forced into favored backbone geometry. An inherited outlier is not automatically experimentally correct. Parent-sidechain missingness was tracked: missing atoms were not misclassified as rotamer nonoutliers.

Every backbone atom is unchanged from the preceding CCTBX candidate (maximum shift 0.0 A at saved coordinate precision). Local verification found zero CA chirality-sign flags, zero Ile/Thr CB sign flags, zero nonproline peptide deviations beyond 30 degrees, zero broad bond-length flags and zero nonbonded heavy-atom pairs below 1.2 A. All three fixed edits and four disulfides were preserved. The five task-specified CDR loops and the existing framework alignment masks were not changed. Static RMSD and COM separation are unchanged from the preceding candidate and are not pH results.

Independent validation is unresolved: the new Mol_Probity submission timed out after 120 seconds with no job ID. Experiment: MolProbity - 20261120-123036Z - 137044. The protected local submission record 2367e08091bc483ea680f5dbef15f110 is state unknown with doc_id null. No duplicate was submitted. Its input SHA-256 is recorded in analysis/residual_review/molprobity_submission_unknown.json. Reconcile that exact experiment with the platform before further submission. No native all-atom clashscore, bond-angle validation or CaBLAM report is available for this changed candidate; the preceding candidate's 19 clashes must not be transferred to it.

Residue review: analysis/residual_review/residual_outliers.csv. Local comparison: analysis/residual_review/targeted_repair_comparison.csv. Full local structural QC: analysis/targeted_structural_final/static_qc_and_geometry.json. Previous report and manifests: logs/pre_targeted_rotamers/.

No MD was launched. Matched-solvent preparation, validated coupled constant-pH/GaMD sampling, conventional comparisons and pH-specific landscapes remain unexecuted/deferred. The whole original case study is not complete.

# Previous independently measured CCTBX stage (historical; different candidate)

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
