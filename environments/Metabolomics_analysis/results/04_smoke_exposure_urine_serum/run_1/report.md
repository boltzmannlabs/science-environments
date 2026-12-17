# Cigarette-smoke exposure — urine and serum metabolomics (9 weeks)

## Accession assignment
- **MTBLS15779 = urine** (Rattus norvegicus, BTO_0001419 urine; study design type: urine).
- **MTBLS15773 = serum** (Rattus norvegicus, Serum; study design type: Serum).

## Files used (downloaded from public MetaboLights FTP)
Per accession, the 9-week biologically active samples are identified from:
- `i_Investigation.txt` (study title, description, protocol)
- `s_MTBLS<accession>.txt` (ISA-Tab samples: 160 bio samples + 18 QC; columns Factor Value[Time], Factor Value[Dose])
- `a_MTBLS<accession>_LC-MS_<polarity>_reverse-phase.txt` (ISA-Tab assays)
- `m_MTBLS<accession>_LC-MS_<polarity>_reverse-phase_v2_maf.tsv` (metabolite assignment + intensity table, negative and positive polarity)

## Sample selection
- Restrict to **9-week** samples (Factor Value[Time] = 9week), exclude all QC (QC01–QC09 per polarity) and exclude pooled/blank samples.
- **Urine** (MTBLS15779): 10 control (`U_9w_n_*_NEG/POS`) + 10 smoke (`U_9w_p_*_NEG/POS`); per polarity both 20 samples present.
- **Serum** (MTBLS15773): negative polarity 10 control (`S_9w_n_*_N`) + 10 smoke (`S_9w_p_*_N`); positive polarity 10 control (`S_9w_n_*_P`) + 9 smoke (`S_9w_p_*_P`; **S_9w_p_1_P missing** — its column is absent). Serum positive polarity is therefore n=10 control / n=9 smoke.
- Sample type: urine 10/10, serum 10/9 (negative 10/10).

## Normalization decision
Per polarity per biofluid, data were **not already normalized** by the depositors (no normalization was applied in the files; intensities are raw). We normalized by a **median-per-sample normalization within each polarity** (divide each sample's intensities by the median of that sample's positive intensities across the 1036/859 detected metabolites). Motivations:
- This is standard for untargeted LC-MS: it corrects for global sample-to-sample intensity differences (injection volume, matrix effects) while preserving relative metabolite levels, without assuming that any particular metabolites are unchanged.
- Median normalization per sample is robust to outliers (some metabolites vary strongly by exposure).
- A follow-up check: per-sample median intensity in the 9-week urine samples differed across samples by several fold (e.g. U_9w_n_1 ≈ 6.5e6 vs U_9w_n_4 ≈ 2.8e6 negative; 2.8e6 vs 1.4e6 positive), confirming that global scaling was needed.
- Log2 transform with a pseudo-count (half-minimum positive intensity in the normalized matrix) before testing.
- QC samples were excluded from all statistics; no absolute quantification values were assumed.

## Method
- Per polarity: (1) drop rows with missing metabolite annotation (names = "nan"), (2) median-per-sample normalization, (3) log2 transform with pseudo-count, (4) Welch's two-sample t-test (smoke vs control) per metabolite per polarity, combining negative (10/10) and positive (10/10 urine, 10/9 serum) polarities into one test set.
- Multiple testing correction: Benjamini–Hochberg across all tested metabolites per biofluid. Significant at FDR < 0.05.
- Direction reported as smoke relative to control (positive log2 fold change = up in smoke).
- 2 serum positive-polarity metabolites with identical zero variances were dropped (no test possible).

## Results
- **Urine**: 1036 metabolites tested (352 negative-polarity + 684 positive, minus 1 row with empty annotation); 146 significant (FDR < 0.05). Top: Hydroxycotinine (log2FC 5.46, FDR 5.7e-12), Formyl-5-hydroxykynurenamine (4.57, 5.7e-12), Nornicotine (4.88, 1.1e-11), (R)C(R)S-S-Propylcysteine sulfoxide (5.11, 2.1e-11), 2-Hydroxypyridine (4.98, 1.8e-9), Cotinine (4.20, 7.7e-8).
- **Serum**: 859 metabolites tested (269 negative + 590 positive); 32 significant. Top: Cotinine (1.91, FDR 0.00095), 3-Methoxy-4-hydroxyphenylethyleneglycol sulfate (0.54, 0.0016), N-Acetylglutamic acid (-7.29, 0.0018), Trimethylamine N-oxide (1.75, 0.0022), N4-Acetylcytidine (0.70, 0.0043).

## Biofluid comparison
- **Both urine and serum**: 6 metabolites — 2-Hydroxypyridine (up/up), Acetone cyanohydrin (down/up), Cotinine (up/up), Guanidoacetic acid (down/up), L-Nicotine (up/up), Trimethylamine N-oxide (up/up).
- **Urine only**: 140 metabolites. **Serum only**: 26 metabolites.

## Caveats
- Annotation-file columns `database_identifier`, `chemical_formula`, `smiles`, `inchi`, `database`, `database_version`, `reliability` are empty (NaN) for all rows in the negative-polarity files; positive-polarity rows have empty `database_identifier` and `chemical_formula` too. Only `metabolite_identification`, `mass_to_charge` and `retention_time` are populated. Empty fields are reported as blank in the output CSVs.
- Urine's 9-week positive/negative values are noisy (raw intensities up to ~1e10), and many metabolites were at/near the noise floor; median normalization partially mitigates this but does not eliminate it.
- QC-based batch drift correction (e.g. QC-RLSC) was not applied — this is a limitation; QC were used only as a sanity check of consistency.
- Serum positive polarity lacks S_9w_p_1_P (one sample absent).

## Files
- results/urine_differential_metabolites.csv (146 rows)
- results/serum_differential_metabolites.csv (32 rows)
- results/urine_all_metabolites.csv (1036 rows)
- results/serum_all_metabolites.csv (859 rows)
- results/biofluid_comparison.csv (172 rows)
- results/run_log.md
