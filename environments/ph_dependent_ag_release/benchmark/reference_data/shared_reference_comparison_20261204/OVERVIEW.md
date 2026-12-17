# Calculated results and reference comparisons — overview

Generated 2026-12-04T09:54:24.809999+00:00. Only calculated and compared values appear below.

## Figures

- [Task 001: preparation distance means](figures/task001_preparation_distance_means.png)
- [Task 002: mutation-site model pKa](figures/task002_mutation_site_pKa.png)
- [Task 002: protonated fractions at both pHs](figures/task002_protonated_fractions.png)
- [Task 002: imposed charge contrasts](figures/task002_imposed_charge_contrast.png)

## Task 001 — W1 (calculated and compared)

- Calculated restrained NPT preparation means, HCDR3–LCDR3 backbone COM distance: 11.406715 Å (pH 6.0), 11.405643 Å (pH 7.4); contrast 0.001073 Å.
- Calculated static introduced-histidine pKas: L89 0.95, L91 3.15, H108 −0.72.
- Compared with Hong et al. (2021), DOI 10.3390/biom11020334: published production CpHMD distances approximately 15 Å (pH 6.0) and 12 Å (pH 7.4) against our calculated preparation means above. Full table: Task-001 clear_results_table.csv and reference_vs_generated.csv.

## Task 002 — 40G5c panel (calculated and compared)

- Calculated static mutation-site pKas: T89D 10.37, Q90E 6.74, I93H 6.04, Q90E/I93H 6.75 (Glu) / 6.03 (His).
- Calculated protonated fractions at pH 5.0 and 7.4 for every mutation site (figure above; values in mutation_site_static_comparison.csv).
- Calculated imposed acidic−physiological protein charge contrasts: parent 6, T89D 7, Q90E 7, I93H 7, Q90E/I93H 8 (elementary charge).
- Compared with La Sala et al. (2026), DOI 10.1080/19420862.2026.2658902: published SPR KD (pH 6.0/7.4) and conformational cluster counts for the five variants tabulated against our calculated static values. Full tables: Task-002 clear_results_table.csv, reference_SPR_vs_generated_static.csv and reference_cluster_comparison.csv.

## Machine-readable tables

- results_comparison.xlsx (Readme, Task1_results, Task2_results, Static_pKa sheets)
- results_comparison.txt (plain-text equivalent)

Sources: [1] Hong et al., Biomolecules 2021, 11(2):334. [2] La Sala et al., mAbs 2026, 18(1):2658902.
