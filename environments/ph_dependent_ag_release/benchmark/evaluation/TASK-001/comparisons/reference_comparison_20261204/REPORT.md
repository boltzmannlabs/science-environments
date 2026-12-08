Task 001: post-hoc reference comparison

Reference identified: Hong et al., Biomolecules (2021), DOI 10.3390/biom11020334, PMCID PMC7926962.[1]
The match is based on W1-Humira, starting structure 4NYL, pH 6.0/7.4 and the GaMD/CpHMD protocol; it does not newly verify the complete engineered sequence against publication-derived sequence evidence.[1]

Published result
The paper reports W1 loop-center separation of approximately 15 A at pH 6.0 and 12 A at pH 7.4 in its 200-ns CpHMD analysis.[1]
It reports pH-dependent PMF conformations and near-zero W1 ELISA signal under acidic conditions, with detectable neutral-pH binding.[1]

Our frozen results
The restrained NPT preparation means are 11.406715 A at pH 6.0 and 11.405643 A at pH 7.4; the contrast is 0.00107257 A.
The corresponding CDR backbone RMSD means are 0.437375 and 0.437905 A.
These are preparation diagnostics, not equilibrated production results; no PMF, assay binding, affinity or release rate was generated.
Static model pKas are L89H 0.95, L91H 3.15 and H108H -0.72. This particular fixed scaffold does not predict those histidines to switch appreciably around pH 6.0-7.4.

Interpretation
Our available data do not demonstrate the published large acidic rearrangement or antigen-release behavior.
This is not an equilibrium refutation: restrained preparation and a static pKa calculation do not test the same observable as the reported dynamics and ELISA.
No percentage error, population agreement or inferred KD is reported. Published general histidine pKa expectations are not treated as measured site-specific pKas.[1]

Provenance and scope
Only the already-frozen run_002_nonmd outputs were compared; each input table was checked byte-for-byte against its verified ZIP member.
No MD, new structure optimization, parameter fitting, mutation change, task-definition edit or GitHub operation was performed.
The original task's completion status and previous reports/manifests were not changed.
The quantitative comparison is in reference_vs_generated.csv. Full article XML and its provenance are in benchmark/reference_data/shared_reference_comparison_20261204.

Sources:
[1] https://pmc.ncbi.nlm.nih.gov/articles/PMC7926962 — Hong et al. 2021: W1-Humira, DOI 10.3390/biom11020334
