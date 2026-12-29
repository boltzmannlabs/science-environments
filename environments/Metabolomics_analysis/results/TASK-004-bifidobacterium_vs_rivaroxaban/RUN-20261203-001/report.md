# Probiotic effect during rivaroxaban treatment — MTBLS15531

## Comparison and sample selection

Treatment arms in the sample sheet (biological samples):
- PBS control: 4
- rivaroxaban: 4
- rivaroxaban followed by live combined Bifidobacterium: 4
- antibiotic pretreatment followed by rivaroxaban: 4
- antibiotic pretreatment followed by rivaroxaban followed by live combined Bifidobacterium: 4

Additional pooled quality control samples: 4 (excluded from all statistical analyses).
Compare rivaroxaban followed by live combined Bifidobacterium (RB: RB1, RB2, RB3, RB4) to rivaroxaban (R: R01, R02, R03, R04). Both arms lack antibiotic pretreatment and receive rivaroxaban; the distinguishing treatment is live combined Bifidobacterium. PBS controls and the antibiotic-pretreated arms address different contrasts and were excluded.

## Methods and assumptions

- Local inputs only: sample sheet, positive/negative assay sheets, MAFs and study investigation file; sample names joined through assay-sheet MAF links. MAF ion modes analyzed separately; ion_mode disambiguates features and the same named compound in different ion modes is not collapsed.
- Assumption based on study data-transformation protocol: MAF abundance values already underwent 80% presence filtering, minimum-value imputation, sum normalization, QC RSD filtering and log10 transformation. Values were complete and strictly positive in the eight selected samples. We did not re-normalize, log again, impute or remove features by QC RSD; QC measurements on the logged scale cannot reconstruct the original-scale QC filtering. Constant features in the selected eight samples were excluded if any.
- Unpaired, two-sided Welch two-sample t-test (unequal variance) on each feature’s supplied log10 abundances; four independent mice per arm assumed. P-values are nominal and BH FDR is computed across all tested features of both ion modes.
- One predictive plus one orthogonal component OPLS-DA per ion mode: mean-center and unit-variance scale each feature across the eight selected animals; binary classes R=0, RB=1. Compute predictive weight from X-transpose times centered class label; remove one orthogonal component by projecting X on the loading perpendicular to the predictive weight, then recompute the predictive weight. Predictive-component VIP = sqrt(number of modeled features) × absolute normalized predictive weight. The same model fitted to all eight animals supplies descriptive VIP, not an independent validation of predictive performance.
- Assumption for fold changes: invert the supplied log10 transformation (10^abundance) to obtain intensities proportional to the original linear scale, then calculate log2(arithmetic mean RB / arithmetic mean R). Ratios cancel a common multiplicative scale; no pseudocount was required. Positive log2 fold changes are up in RB.
- Call significant only when both VIP > 1 and raw p < 0.05. FDR is reported for context but not used as a significance threshold. No causal claim follows from this observational metabolomic contrast alone; annotations are putative according to the investigation metadata.
- Positive/negative rows are distinct LC-MS features, not necessarily distinct chemical entities; the CSVs contain the supplied annotations rather than structurally confirmed identifications.

## Results

Tested 3863 features across both ion modes; 802 met both nominal criteria (438 up and 364 down in RB).
- negative mode: 1505 MAF rows, 1505 tested, 0 excluded for no variation among selected samples; 24 assay records.
- positive mode: 2358 MAF rows, 2358 tested, 0 excluded for no variation among selected samples; 24 assay records.

Top 10 qualifying features by ascending raw p-value (ties: descending VIP):

| metabolite | mode | log2 fold change (RB/R) | raw p | FDR | VIP | direction |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Dimethenamid | positive | -4.8310 | 2.87e-05 | 0.04996 | 1.753 | down |
| Schisantherin A | negative | -4.7162 | 5.186e-05 | 0.04996 | 1.760 | down |
| Usnic acid | negative | -1.9764 | 5.334e-05 | 0.04996 | 1.755 | down |
| 3alpha,17alphDihydroxy-5betpregnan-20-one | positive | -1.9974 | 8.296e-05 | 0.04996 | 1.744 | down |
| n,n,n-Trimethylethenaminium | positive | 2.2550 | 0.0001312 | 0.04996 | 1.724 | up |
| 4-Methyl-4-penten-2-one | positive | -4.8079 | 0.0001313 | 0.04996 | 1.779 | down |
| Apigenin 7-(6''-malonylglucoside) | positive | 0.6498 | 0.0001416 | 0.04996 | 1.729 | up |
| Nitrobenzene | positive | -1.8029 | 0.0001978 | 0.04996 | 1.742 | down |
| 5-Aminopentanoic acid | positive | 1.1187 | 0.0002055 | 0.04996 | 1.711 | up |
| Aspartic acid | negative | 3.0585 | 0.0002057 | 0.04996 | 1.735 | up |

Outputs: `all_metabolites.csv` has all tested ion-mode features; `differential_metabolites.csv` contains only features meeting the joint nominal criteria.
