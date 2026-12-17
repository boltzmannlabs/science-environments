# Task 1a — rivaroxaban versus PBS control

Samples: PBS control NC1–NC4 (n=4); rivaroxaban R01–R04 (n=4), in each ion mode. 
ISA-Tab mapping: each MAF abundance header matches an assay `MS Assay Name`, which maps through assay `Sample Name` to sample-sheet `Factor Value[Treatment]`. Both modes have 24 mapped columns: NC1–NC4 (PBS), R01–R04 (rivaroxaban), RB1–RB4, ABX-R1–ABX-R4, ABX-RB1–ABX-RB4 (other treatments), QC01–QC04 (pooled QC). The latter 16 columns per mode were excluded from all statistics.

Result: 3863 tested features (negative 1505, positive 2358); 295 significant by VIP > 1 and nominal p < 0.05 (172 up, 123 down in rivaroxaban).

Methods and assumptions: The investigation data-transformation protocol states prior 80% detection filtering, minimum-value imputation, sum normalization, QC-RSD filtering, then log10 transformation. We assume the supplied positive MAF values are those already-processed log10 intensities (absolute processing cannot be independently reconstructed without raw files). All selected values are finite and positive, so no further missing-value imputation, normalization or log transformation was applied. Two-sided Welch two-sample t-tests on log10 intensities; OPLS-DA fit independently by ion mode (one orthogonal and one predictive component) to centered, Pareto-scaled log10 intensities. Predictive VIP is sqrt(number of mode-specific features) × absolute normalized predictive weight; no threshold tuning or supervised feature preselection. Fold change is log2(mean rivaroxaban / mean PBS), with means on the back-transformed linear abundance scale (10^MAF value); FDR is BH across all tested rows, reported but not used for calling.

Top 10 significant features by nominal p-value (annotations can recur across modes):

| Metabolite | m/z | log2 FC | p | VIP |
|---|---:|---:|---:|---:|
| Dantrolene | 313.0573 | -1.847 | 0.00024 | 2.195 |
| (1R,2S,4S,5S,9R,10S,13R,14S,16R)-5-(hydroxymethyl)-5,9,14-trimethy15-oxapentacyclo[11.3.1.01,10.04,9.014,16]heptadecan-2-ol | 321.2417 | -1.832 | 0.000499 | 2.124 |
| Phe-Phe | 313.1547 | 1.887 | 0.000514 | 2.158 |
| Bovinic acid | 315.2099 | -1.511 | 0.000552 | 1.975 |
| Tyr-pro | 323.1254 | 3.866 | 0.000587 | 3.121 |
| Avocadyne 1-acetate | 309.2417 | 1.783 | 0.000641 | 2.104 |
| 4-(Methyloxy)-2,3,6a,9tetrahydrocyclopenta[c]furo[3',2':4,5]furo[2,3-h]chromene-1,11-dione | 311.0565 | -3.847 | 0.000715 | 3.156 |
| Eremopetasitenin A1 | 387.1794 | -0.923 | 0.000921 | 1.504 |
| (S)-4-(4-Methylphenyl)-2-pentanone | 159.1168 | -1.178 | 0.00102 | 1.692 |
| 2,5-Dihydroxybenzaldehyde | 119.0165 | -2.773 | 0.00122 | 2.619 |

Problems/limitations: Input files were placed directly in `task 1/`, not a `data/` subfolder; originals were not changed. No missing/nonpositive selected measurements were found. Annotated identities are putative per investigation protocol; the same name in two ion modes represents separate measured features. Four biological samples per group and supervised OPLS-DA make VIP and nominal calls exploratory, not proof of molecular identity or independent validation.
