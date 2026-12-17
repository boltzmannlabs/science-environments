Task 002 non-MD evaluation

The correct 9T46/40G5c static panel is prepared and evaluated. No new MD was run. The original MD-dependent task remains INCOMPLETE, now by explicit user scope rather than lack of the correct static target.

Executed:
  Verified deposited H/L entity identities, removed epitope chain P, mapped nine requested sites and built the parent plus four exact variants. L89/L90/L93 map to coordinate residues 95/96/99. Heavy constant labels use documented EU correspondence; light variable labels use formal Kabat.
  Added explicit carboxamide caps (NHE force-field template; native PDB alias NH2), retained all four observed intrachain disulfides, prepared ten ff14SB/TIP3P states with 0.15 M NaCl and initial clearance at least 15 A, and executed bounded static minimization on the RTX 3060 through OpenCL. Context step count/time stayed zero.
  Verified each imposed task-site charge from native NonbondedForce parameters; all non-target assignments are frozen. These are mechanistic charge perturbations, not sampled titration.
  Ran PROPKA on five comparable fixed-scaffold models, then evaluated independent-site model fractions at pH 5.0 and 7.4. These are not the 100-ns CpHMD results, temperature-calibrated occupancies or affinity predictions.
  Exported static backbone/loop geometry and explicitly defined custom PCA-frame orientation descriptors. One model is not a distribution; these are not unbiased-ensemble means or ABangle outputs.

Verified imposed acidic-minus-physiological protein charge contrasts (elementary charge):
  parent: 6
  T89D: 7
  Q90E: 7
  I93H: 7
  Q90E_I93H: 8

Preparation and comparability limitations:
  Observed fragments are H1-220 and L1-219. Deposited H221-224 are unresolved and were not invented; potential native interchain connectivity involving missing H222 remains unresolved. Caps are placed at the declared observed boundaries. This is an explicit construct adaptation.
  The input-only loop atom specification is absent. Standard Kabat loops and custom static frame geometry are labeled alternative definitions, not exact primary clustering comparability.
  The initial PDBFixer GLN-to-GLU repair placed OE2 within about 0.9 A of CG. Q90E-containing static copies were repaired by a documented isosteric mapping of deposited GLN NE2 to GLU OE2, preserving all other heavy coordinates. Original defective models and attempts remain.
  Repaired-atom branches used separately recorded double-precision minimization. A remaining Q90E physiological case had a short periodic chloride-water contact and received supplemental static ion-only then full minimization. Relaxation histories differ; minimized structures/energies are diagnostics, not a matched pH-effect estimate.
  Bounded 100-iteration minimizations do not establish full convergence or equilibration. Residual forces, local proximity counts and chirality-sign checks are exported without adding an arbitrary pass/fail scoring objective. Fixed-scaffold models, not differently relaxed models, underpin the pKa comparison.
  An interrupted command left empty outputs. Parent minimizations were not repeated; the acidic parent static state was recovered from saved rounded PDB coordinates and constraint projection, with its precision loss recorded. Other incomplete hydration/setup artifacts were rebuilt only after preserving the empty remnants. Atomic writes were then enabled.
  Earlier clearance-origin, position-container and cap-alias postprocessing failures remain in runs/. A finite whole-system energy increase in a mixed-precision trial was documented rather than converted into an invented result or affinity.
  Disulfide-associated native PROPKA sentinel values are excluded from physical pKa/fraction estimates and listed separately.

Not calculated: primary conformational cluster counts, cluster populations/sampling curves from correct-target dynamics, physical parental titration histories, representative-trajectory stability, unbiased orientation distributions or production confidence intervals. No result from the imported wrong-target systems was reused as a 40G5c result.

Main files: preparation_summary.csv, imposed_charge_comparison.csv, imposed_charge_registry.csv, static_protonation_estimates.csv, task_site_static_protonation.csv, fixed_scaffold_geometry.csv, static_minimized_geometry.csv, site_validation.csv, residue_map.csv and stage_inventory.csv.

All imported data, task definitions and failed-attempt evidence are preserved. No publication/reference numerical outcomes were consulted; only authoritative structure data and numbering implementation/reference tables were used. No GitHub changes were made.

Static model comparisons (fixed-scaffold PROPKA; not MD):
  T89D L89 ASP: model pKa 10.37; protonated fraction at pH 5.0 = 1.0000, at pH 7.4 = 0.9989.
  Q90E L90 GLU: model pKa 6.74; protonated fraction at pH 5.0 = 0.9821, at pH 7.4 = 0.1795.
  I93H L93 HIS: model pKa 6.04; protonated fraction at pH 5.0 = 0.9164, at pH 7.4 = 0.0418.
  Q90E_I93H L90 GLU: model pKa 6.75; protonated fraction at pH 5.0 = 0.9825, at pH 7.4 = 0.1829.
  Q90E_I93H L93 HIS: model pKa 6.03; protonated fraction at pH 5.0 = 0.9146, at pH 7.4 = 0.0409.
  T89D illustrates an important disagreement: this model predicts the introduced Asp to remain mostly neutral at both conditions, whereas the task deliberately imposes neutral/negative contrast. The state map is a mechanistic perturbation, not evidence of physical titration. Native imposed charges and static predictions are kept separate in task_site_model_vs_imposed.csv. No affinity or release ranking is inferred.

Native read-back (December 4, 2026):
  All ten selected systems have the verified fixed sequences, two actual N--H/H carboxamide caps, four preserved intrachain disulfides, TIP3P partial charges, PME and positive physical masses. All 2170 non-target residue charge pairs are unchanged across conditions. All recorded context times and integration step counts are zero. See native_system_validation.json.
  The ion-relaxation recovery was supplemented with a native same-precision frozen-coordinate control; its original failed cross-precision check is retained. Final disulfide distances and energy change were independently recalculated instead of copying stale values from the prior branch.
