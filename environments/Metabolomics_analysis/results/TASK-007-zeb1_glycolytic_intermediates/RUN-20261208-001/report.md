# Task 6 — Glycolytic intermediates in Zeb1 knockout hearts

**Dataset:** MetaboLights MTBLS15833 | **Organism:** Mus musculus (heart) | **Study:** ZEB1/TEAD1 metabolic reprogramming in cardiac HF

## MAF inventory and usability

| File | Rows | Values present? | Usable? |
|------|------|-----------------|---------|
| `m_MTBLS15833_LC-MS_negative_hilic_v2_maf.tsv` | 480 | Yes — every WT/KO/QC column has 480/480 non-empty cells | **Yes** |
| `m_MTBLS15833_LC-MS_negative_reverse-phase_v2_maf.tsv` | 601 | No — every WT/KO/QC column is completely empty (0/601 per column) | **No** (assignments only, zero abundances) |
| `m_MTBLS15833_LC-MS_positive_reverse-phase_v2_maf.tsv` | 743 | No — every WT/KO/QC column is completely empty (0/743 per column) | **No** (assignments only, zero abundances) |

**Decision:** only the **negative HILIC** MAF is used for statistics. The reverse-phase files are noted for identification context only.

## Samples

- **Control (Zeb1 fl/fl):** WT1–WT6 (n = 6)
- **Knockout (Zeb1 cKO):** KO1–KO9 (n = 9)
- **Excluded:** QC01–QC03 (no genotype in the sample sheet; QC samples, excluded from all statistics as required)

Group assignment is via `Factor Value[Genotype]` in `s_MTBLS15833.txt`; sample→column mapping is via `a_MTBLS15833_LC-MS_negative_hilic.txt` / `MS Assay Name`.

## Target metabolites identified (negative HILIC MAF)

| Metabolite | Row name | Database identifier | m/z | Reliability |
|-----------|----------|--------------------|----| ------------|
| glucose-6-phosphate | D-Glucose 6-Phosphate | HMDB0001401 | 259.02 | 1a |
| fructose-6-phosphate | Fructose-6-phosphate | HMDB0000124 | 259.02 | 1b |
| phosphoenolpyruvate | Phosphoenolpyruvate | HMDB0000263 | 166.98 | 1b |
| fructose-1,6-bisphosphate (listed as 1,6-di-O-phosphono-D-fructose) | 1,6-di-O-phosphono-D-fructose | 84951 (PubChem) | 338.99 | 1b |
| 3-phosphoglycerate | 3-Phosphoglyceric acid | HMDB0060180 | 184.99 | 1b |
| glucose (upstream, for context) | Glucose | HMDB0304632 | 179.0559 | 2 |

Other glycolytic-relevant rows in the MAF (e.g. Glycerol 3-Phosphate, alpha-D-glucose-1-phosphate, UDP-glucose, Glyceraldehyde) were **not** selected as glycolytic intermediates for this test; only the rows above are reported. Glyceraldehyde-3-phosphate is only present in the **unusable** negative reverse-phase file, so it is not testable from usable data.

## Preprocessing

Per the metabolomics-differential-analysis skill (median normalization, NOT total intensity):
- Per-sample median normalization across all 480 detected rows within the usable MAF: divide each sample by the median of its positive-intensity values.
- Log2 transform with pseudo-count = 0.5 × minimum positive normalized intensity = 0.001055 (all rows are positive; pseudo-count is effectively negligible).
- QC samples excluded.
- No batch correction was applied; no QC-based correction was available from these files (they contain no QC-specific normalization metadata).

## Statistical test

Welch's two-sample t-test (KO vs control) on log2 normalized intensities, one test per metabolite, n = 6 (control) and n = 9 (KO). Benjamini–Hochberg FDR (n = 6 tested metabolites). Direction = KO relative to control; significant = BH q < 0.05.

## Results

| Metabolite | log2 fold change (KO/Ctrl) | p-value | BH q | Direction | Conclusion |
|-----------|---------------------------|---------|------|-----------|------------|
| D-Glucose 6-Phosphate (HMDB0001401) | **+2.76** (≈ 6.7×) | 3.6e-08 | 7.3e-08 | higher | **higher** |
| Fructose-6-phosphate (HMDB0000124) | **+2.31** (≈ 5.0×) | 2.9e-08 | 7.3e-08 | higher | **higher** |
| Phosphoenolpyruvate (HMDB0000263) | **+1.07** (≈ 2.1×) | 3.9e-04 | 3.9e-04 | higher | **higher** |
| 1,6-di-O-phosphono-D-fructose (84951) | **+4.05** (≈ 16.9×) | 2.7e-10 | 1.7e-09 | higher | **higher** |
| 3-Phosphoglyceric acid (HMDB0060180) | **+1.32** (≈ 2.5×) | 1.8e-07 | 2.7e-07 | higher | **higher** |
| Glucose (HMDB0304632, upstream context) | **+3.30** (≈ 9.7×) | 2.3e-07 | 2.7e-07 | higher | **higher** |

(BH q-values are shown so the significance determination is transparent; p < 0.001 for all six regardless.)

## Interpretation

All upstream glycolytic intermediates and the three named metabolites (glucose-6-phosphate, fructose-6-phosphate, phosphoenolpyruvate) are **significantly higher** in Zeb1 knockout hearts than in floxed controls, with effect sizes of ~2–7× (glucose-6-P ≈ 6.7×, fructose-6-P ≈ 5×, PEP ≈ 2.1×). This indicates **accumulation of upper-pathway intermediates**, not depletion — upstream flux is backed up. The data are consistent with reduced glycolytic flux (or impaired downstream demand) in the KO: intermediates accumulate because they are not being consumed as quickly, e.g., because pyruvate kinase / downstream metabolism is impaired. The background states that ZEB1 activates glycolytic genes including PKM1, and that Zeb1 cKO leads to impaired glycolysis; the observed accumulation of upper-pathway intermediates is the expected direction for a downstream block.

Caveats:
- I did not look up or use the published findings for MTBLS15833; this is an independent analysis.
- Phosphoenolpyruvate is a lower-pathway intermediate at the pyruvate kinase step, but it too is elevated, consistent with upstream accumulation propagating to the final upstream step before the KO-blocked enzyme. Note also that the ZEB1–TEAD1–PKM1 axis is upstream of this lower-pathway step.
- Glucose and 3-phosphoglycerate are additional glycolytic-context intermediates; they are not on the three required target metabolites but corroborate the pattern.
- QC samples were excluded but no QC-based batch correction was applied; the study design (n=6 control, n=9 KO) limits statistical power; all results are directionally consistent.

## Assumptions

1. The negative HILIC MAF is the most appropriate single source for statistics because it is the only MAF containing abundance values.
2. Control = Zeb1 fl/fl (WT1–6); KO = Zeb1 cKO (KO1–9); QC01–03 excluded.
3. Fold change = KO relative to control; positive log2FC = higher in KO.
4. Per-sample median normalization (skill-recommended); no internal standards present, so no internal-standard normalization.
5. Pseudo-count = 0.5 × min positive normalized intensity (negligible because all rows are positive).
6. Welch's t-test (does not assume equal variance); BH q < 0.05 as significance threshold.
7. The three target metabolites are identified by exact metabolite_identification match; no alternate spectra are summed or merged.
8. 1,6-di-O-phosphono-D-fructose is the deposited name for the fructose-1,6-bisphosphate-like species (m/z 338.99) and is reported as such with the deposited identifier; it is not renamed.

## Errors / failures / changes of approach

- Run-log JSON dump step failed on a numpy bool not being JSON serializable (the analysis itself completed and `answer.csv` was written). The summary JSON was removed; only `answer.csv`, `report.md`, and this run log are required outputs.
- Reverse-phase MAF files contain no abundance values (all sample columns empty) and cannot be used for statistics; they were excluded rather than treated as usable.
- BH computation was written carefully (cumulative-min-from-the-end) rather than naive per-row formula; all null p-values are far below the threshold regardless of correction.

## Workflow summary

1. Listed `input/` files and confirmed the MAF inventory (one usable MAF, two empty).
2. Parsed `s_MTBLS15833.txt` (18 samples, genotype column) and the negative HILIC MAF.
3. Verified target metabolite rows by exact match (six metabolites selected).
4. Applied per-sample median normalization and log2 transform with pseudo-count.
5. Ran Welch's t-test KO vs control with BH-FDR; wrote `answer.csv`.
6. Wrote this report.
