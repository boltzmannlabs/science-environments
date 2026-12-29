# Task 5 (metab_05) — run log

## Hypothesis (before analysis)
Live combined Bifidobacterium (LCB) is expected to change fecal metabolites via
the gut microbiota. Therefore:
- Comparison A (rivaroxaban+LCB vs rivaroxaban, intact microbiota) should show
  a set of metabolite changes.
- Comparison B (antibiotics+rivaroxaban+LCB vs antibiotics+rivaroxaban,
  depleted microbiota) should show a weaker/overlapping set.
- We expect many LCB-induced changes to be microbiota-dependent (significant in A
  but not in B), with a smaller shared overlap, and few antibiotic-only effects.

## Workflow
1. Loaded the three input types (sample sheet, two MAFs, assay files) and the i_Investigation.txt metadata.
   - Sample groups: NC (4), R (4), RB (4), ABX-R (4), ABX-RB (4), QC (4).
   - Extracted only the 20 experimental samples (excluded QC).
2. Two MAFs analyzed separately by ion mode (negative: 1505 features; positive: 2358 features). Features with any missing value among the 8 samples in each comparison were checked (none found).
3. For each comparison (A: RB vs R; B: ABX-RB vs ABX-R), built the 8-sample matrix per mode, centered per feature (row) across the 8 samples, scaled by row SD, and computed:
   - Single-component OPLS-DA VIP by hand (ropls/mixOmics/Python OPLS packages unavailable; pip install of ropls was blocked/unresolvable).
   - Welch two-sample t-test for p-value.
   - Log2 fold change = log2(10) * (mean_treatment - mean_control).
   - Significant = VIP > 1 AND p < 0.05.
4. Classified every feature significant in at least one comparison into
   microbiota_dependent (A only), shared (both, same direction), antibiotic_only (B only), discordant (both, opposite direction).
5. Wrote required outputs to results/ and outputs/.

## Errors / changes of approach
- ropls, mixOmics, statsmodels OPLS-DA VIP: none available. `pip install ropls` and `pip install pls` failed or were blocked. Implemented the single-component Wold/Eriksson VIP formula manually in Python (see results/analyze.py).
- The first attempt to write comparison_A.csv / classification.csv contained 14 extra columns; this was trimmed to the required schema (metabolite, direction_A, direction_B, category) for classification.csv and (metabolite, database_identifier, log2_fold_change, p_value, vip, direction) for comparison_A/B.csv.
- During debugging, a pandas `keepdims` keyword was unsupported for `.mean()`; the orientation of the per-feature scaling (p_features x n_samples) was also corrected. The VIP formula's denominator was simplified to (X*t)^2.sum(axis=0) after a matmul dimension error. All scripts were re-run to produce the final outputs.

## Final outputs
- outputs/comparison_A.csv (802 rows, header + 802 data rows).
- outputs/comparison_B.csv (554 rows).
- outputs/classification.csv (1245 rows).
- results/report.md.
- results/run_log.md.
- results/analyze.py, results/classify.py (code).
- results/all_results.tsv (intermediate, 7726 rows = 7726 feature x comparison rows).

## Limitations
- VIP was computed manually, not via ropls; small numerical differences vs the reference package are possible (most importantly, VIP values are expected to match for the single-component case).
- No multiple-testing correction applied, as specified in the task.
- Metabolite identifiers were kept as the raw annotation provided by the MAF; the same database_identifier appearing in both ion modes is treated as a distinct feature because the metabolite_identification labels and measurements differ.
