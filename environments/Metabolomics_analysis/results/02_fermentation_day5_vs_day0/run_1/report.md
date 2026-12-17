# Fermentation day 5 versus day 0 — MTBLS15855

## Source and sample mapping

Only the supplied local `input/` snapshot was used (the prompt's `data/` directory was not present). The `s_` sample sheet supplies fermentation time in days; each `a_` assay maps its sample to the corresponding MAF abundance column using `MS Assay Name` (equal to `Sample Name`; `Derived Spectral Data File` is empty here). Mapping was verified for every abundance column in both MAFs:

| Ion mode | MAF abundance column | Sample | Day | Use |
|---|---|---|---:|---|
| negative | YD0_1 | YD0_1 | 0 | included |
| negative | YD0_2 | YD0_2 | 0 | included |
| negative | YD0_3 | YD0_3 | 0 | included |
| negative | YD1_1 | YD1_1 | 5 | included |
| negative | YD1_2 | YD1_2 | 5 | included |
| negative | YD1_3 | YD1_3 | 5 | included |
| negative | YD2_1 | YD2_1 | 20 | excluded: day 20 |
| negative | YD2_2 | YD2_2 | 20 | excluded: day 20 |
| negative | YD2_3 | YD2_3 | 20 | excluded: day 20 |
| positive | YD0_1 | YD0_1 | 0 | included |
| positive | YD0_2 | YD0_2 | 0 | included |
| positive | YD0_3 | YD0_3 | 0 | included |
| positive | YD1_1 | YD1_1 | 5 | included |
| positive | YD1_2 | YD1_2 | 5 | included |
| positive | YD1_3 | YD1_3 | 5 | included |
| positive | YD2_1 | YD2_1 | 20 | excluded: day 20 |
| positive | YD2_2 | YD2_2 | 20 | excluded: day 20 |
| positive | YD2_3 | YD2_3 | 20 | excluded: day 20 |

Day 0: YD0_1, YD0_2, YD0_3 (n = 3). Day 5: YD1_1, YD1_2, YD1_3 (n = 3). Day 20: YD2_1, YD2_2, YD2_3 (excluded). These same biological samples were measured in two ion modes, not six independent replicates per group. No QC, blank, or pooled entries appear in the supplied sample/assay sheets; none were used.

## Methods and assumptions

- Both MAFs contain 22,343 feature rows (9,304 negative; 13,039 positive). Excluded 18,062 rows labeled `unidentified` (7,957 negative; 10,105 positive), since they are not named metabolites. Retained separate named MAF rows as separate mode-specific measurements; no cross-mode matching or collapsing by name. Distinct features can share a metabolite identity; consequently output rows are measurements rather than unique chemical identities.
- Assumed MAF values are comparable relative abundances within each mode and that the biological tank replicates are independent. The supplied investigation metadata describe prior processing (PQN, QC-based correction and QC CV filtering); raw and QC measurements were not supplied, so these steps were not rerun or independently verified. No extra normalization, imputation, or sample filtering was applied. All target-sample abundances were positive, finite, and nonmissing.
- Per named feature, used an independent, two-sided Welch two-sample t-test on log2(abundance) for day 5 versus day 0. Log transformation addresses right-skew/heteroscedasticity in positive LC-MS intensities; Welch does not assume equal group variances. This is an unpaired analysis (the metadata state independent tanks at each time point).
- Fold change is **log2(mean of original day-5 abundances / mean of original day-0 abundances)**, not the difference of mean log intensities. A positive value means up at day 5. Called differentially abundant only if |log2 fold change| ≥ 0.263 and **raw** two-sided p < 0.05; thresholds are inclusive for fold change and strict for p. FDR is Benjamini–Hochberg adjustment across all finite p-values from both modes and is supplied as a sensitivity measure, not used for calls. No multivariate model was run; VIP is blank. Blank formula/identifier fields reproduce missing MAF values.
- Columns do not include ion mode or a unique feature ID because the required CSV schema does not contain them; row order follows negative-mode MAF then positive-mode MAF. Repeated names/masses across modes are not independent chemical discoveries. All named features, including those lacking database IDs, were retained as putative identifications.

## Findings

- Named features tested: 4,281 (1,347 negative; 2,934 positive). Non-finite t-test p-values: 0.
- Called differential: 788; up in day 5: 511; down in day 5: 277.
- Of called rows, 0 also have BH FDR < 0.05 (descriptive only).

### Top 10 called features by smallest raw p-value

| Metabolite (MAF name) | m/z | log2(day 5 / day 0) | Raw p | BH FDR | Direction |
|---|---:|---:|---:|---:|---|
| Citrusinine I | 282.2518898 | 6.8536 | 1.35e-05 | 0.0568 | up |
| Paraoxon | 551.3975738 | 5.0074 | 2.84e-05 | 0.0568 | up |
| N-Lactoyl ethanolamine phosphate | 231.159345 | 3.1246 | 8.3e-05 | 0.0568 | up |
| 5-Hydroxy Dantrolene | 353.2458373 | 3.1389 | 9.15e-05 | 0.0568 | up |
| 6-Fluoromevalonate | 166.1673322 | 3.2529 | 9.34e-05 | 0.0568 | up |
| Leucyl-Glycine | 171.1129366 | 5.5225 | 0.00012 | 0.0568 | up |
| 6-Mercaptopurine ribonucleoside triphosphate | 569.2260966 | 3.0606 | 0.000128 | 0.0568 | up |
| DL-Lysine | 223.0243589 | 2.4617 | 0.000139 | 0.0568 | up |
| trifluoroquinolone | 200.1395317 | 3.6029 | 0.000153 | 0.0568 | up |
| DG(18:3(9Z,12Z,15Z)/15:0/0:0) | 559.8854192 | 3.6089 | 0.000168 | 0.0568 | up |

## Interpretation and limitations

With only three independent biological samples per group, variance estimates and Welch-test p-values are uncertain, outliers may dominate, distributional assumptions cannot be well checked, and multiple testing increases false-positive risk. Raw-p threshold calls are exploratory rather than confirmed discoveries. The BH values help gauge multiplicity but do not replace independent validation. Annotation is putative, cross-mode duplicates are possible, and no batch correction can be independently checked from this snapshot. Biological interpretation of individual compounds should be validated with additional replicates and standards.

Sources: supplied `input/s_MTBLS15855.txt`, both supplied `input/a_*.txt` files, both supplied `input/m_*.tsv` files, and design/protocol fields of supplied `input/i_Investigation.txt`. No published analyses or results were consulted.
