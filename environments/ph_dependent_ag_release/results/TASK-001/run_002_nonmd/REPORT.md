Task 001 non-MD evaluation

No new MD was executed. The original MD-dependent task remains INCOMPLETE.

Reused the verified 4-ns restrained preparation coordinate dataset (20004 phase records). All four phases are summarized separately; shared NVT/NPT boundary records are not pooled as independent observations.

Descriptive contrasts (pH 6.0 minus 7.4; angstrom):
  NPT_PREPARATION_ONLY, CDR_backbone_RMSD_A: -0.00053033
  NPT_PREPARATION_ONLY, HCDR3_LCDR3_backbone_COM_distance_A: 0.00107257
  NVT_PREPARATION_ONLY, CDR_backbone_RMSD_A: 0.00005648
  NVT_PREPARATION_ONLY, HCDR3_LCDR3_backbone_COM_distance_A: 0.00147487

These contrasts do not demonstrate equilibrium pH-dependent conformations. Block SD/SE and autocorrelation-based effective-frame counts are diagnostics for correlated preparation data, not independent replica estimates.

Static PROPKA predictions were calculated from the retained prepared W1 geometry for 110 raw groups (including eight disulfide-associated sentinel groups), with independent-site fractions evaluated at pH 6.0 and 7.4. These are not sampled protonation states, temperature-calibrated titration validation, or replacements for constant-pH dynamics.

Still unavailable without required MD: production coordinate ensembles, conformational PMFs, basin populations, conventional comparisons, production uncertainty. No finite PMF or fabricated production metric was generated.

Existing input validation, residue maps, sequence-fixed preparation and structural-QC records remain authoritative; no completed preparation stage was restarted.

Validation update (December 4, 2026):
  Use static_protonation_estimates_validated.csv: 102 modeled titratable groups, evaluated at two pHs (204 rows). Eight disulfide-bonded cysteine sentinel groups are excluded from physical pKa/fraction interpretation; raw outputs are preserved.
  The three introduced histidine static pKa estimates are L89H 0.95, L91H 3.15 and H108H -0.72. This particular static model therefore does not place those histidine transitions near pH 6.0-7.4. It is not a validated rejection of the pH-release mechanism: sidechain/model uncertainty, temperature calibration and conformational sampling remain unresolved. Unfavorable model outputs are retained, not tuned.
  stage_inventory.csv lists each original stage and its non-MD/dynamic status. No new dynamics were executed during this non-MD pass. The original dynamic task remains incomplete by the current scope.
