# Benchmark Comparison — task_003_egfr_met_arm_optimization / RUN-20261203-001

## Comparison summary

Computed StaB-ddG values (Workflow A, local) compared against published Rosetta ddGcalc
and experimental assay ddGexp from Sellmann et al. 2016 (J Biol Chem 291:26178-26192, Table 1).

### Comparability classification

| Comparison | Classification | Reason |
|---|---|---|
| Computed vs Rosetta | RELATED_BASELINE | Different predictors (StaB-ddG vs Rosetta ddGcalc); same molecular panel and mutation definitions |
| Computed vs Assay | RELATED_BASELINE | Different measurement type (predicted ddG vs experimental assay ddG); same panel |
| Rosetta vs Assay (source check) | MATCHED_PROTOCOL | Source-reported comparison under the paper's own protocol |

### Key observations

- C225-M sign disagreement preserved: Rosetta predicts -0.7 (stronger), assay measures +1.36 (weaker). This is a source-reported discrepancy, not a computation error.
- C225-L assay value not quantifiable in source; no experimental comparison possible.
- Small-panel (n=5) uncertainty is high; these are evaluator outputs, not published correlation targets.

### Agreement statistics (evaluator outputs)

Mask: 5 finite mutants (C225-M, H1, H2, H3, H). WT excluded (0 by definition). C225-L excluded (no assay value).

| Comparison | Pearson r | Spearman rho | MAE (kcal/mol) | Sign agreement |
|---|---|---|---|---|
| Computed vs Rosetta | 0.187 | -0.300 | 1.254 | 4/5 |
| Computed vs Assay | 0.031 | -0.200 | 1.210 | 3/5 |
| Rosetta vs Assay (source check) | 0.676 | — | — | — |

The source Rosetta values correlate better with assay (r=0.676) than StaB-ddG does.

## Limitations

- Rosetta ddGcalc values were not recomputed (no Rosetta installation); published values used as-is.
- Boltz-2 pairwise split means VH-EGFR interface was not directly predicted.
- StaB-ddG sign convention discrepancy between local README and upstream docs is flagged.
- Values are predictions, not experimental measurements.
