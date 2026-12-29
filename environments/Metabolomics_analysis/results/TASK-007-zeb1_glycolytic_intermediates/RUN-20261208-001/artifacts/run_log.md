# Task 6 run log — hypothesis and workflow record

## Hypothesis (written before analysis)

The background in the task says Zeb1 knockout leads to impaired glycolysis and fatty acid metabolism.
I hypothesize that, in Zeb1 knockout hearts, upstream glycolytic intermediates
(glucose-6-phosphate, fructose-6-phosphate, phosphoenolpyruvate) will be LOWER (or at least not
significantly higher) in KO vs fl/fl controls, consistent with reduced glycolytic flux through the
upper pathway. Phosphoenolpyruvate sits just before pyruvate kinase (PKM1), whose expression is
reduced in KO, so I would expect PEP to be reduced or unchanged downstream of a block. Glucose-6-P
and fructose-6-P are upstream and could plausibly be elevated if flux backs up — I cannot claim the
direction a priori with confidence, so the test will be descriptive.

Caveats: I do not know the published result; this is my pre-analysis hypothesis, not a fact.

## Data inventory (raw files in input/)

- `i_Investigation.txt` — study metadata (MTBLS15833, Mus musculus heart, untargeted, ZEB1/TEAD1)
- `s_MTBLS15833.txt` — 18 samples: WT1-6 (Zeb1 fl/fl), KO1-9 (Zeb1 cKO), QC01-03 (no genotype)
- `a_*.txt` — one per LC-MS method, links samples to MAF columns
- `m_*.tsv` — one MAF per LC-MS method:
  - negative_hilic: 480 metabolite rows; all WT/KO/QC columns full (non-empty)
  - negative_reverse-phase: 601 rows; all sample columns EMPTY (0 non-empty per column)
  - positive_reverse-phase: 743 rows; all sample columns EMPTY (0 non-empty per column)

Decision: only the negative HILIC MAF is usable. Reverse-phase MAFs provide assignments/identification
fields but contain no abundance values.

## Target metabolites in the usable (negative HILIC) file

- glucose-6-phosphate → row: 'D-Glucose 6-Phosphate', HMDB0001401, C6H13O9P, m/z 259.02, reliability 1a
- fructose-6-phosphate → row: 'Fructose-6-phosphate', HMDB0000124, C6H13O9P, m/z 259.02, reliability 1b
- phosphoenolpyruvate → row: 'Phosphoenolpyruvate', HMDB0000263, C3H5O6P, m/z 166.98, reliability 1b
- Also: 1,6-di-O-phosphono-D-fructose (isomer of fructose-1,6-bisphosphate, HMDB? db_id 84951) and
  3-Phosphoglyceric acid (3-PG, HMDB0060180), Glycerol 3-Phosphate (HMDB0000126 — not a glycolytic
  intermediate, skip), Glyceraldehyde (not glycolytic intermediate in the strict sense),
  Glucose (HMDB0304632 — upstream of glycolysis, can test)

## Plan

1. Parse s_MTBLS15833.txt → groups (fl/fl = control; cKO = KO; exclude QC01-03)
2. Use negative HILIC MAF only
3. Median normalization per sample within the file (skill guidance: per-sample median of positive
   intensities across detected metabolites), log2 transform with pseudo-count = 0.5 * min positive
   normalized intensity
4. Welch's two-sample t-test (KO vs control) on log2 values; fold change = KO/control (log2)
5. BH within the tested set; direction from sign of log2FC; conclusion = higher/lower/no significant difference
6. Write results/answer.csv and results/report.md

## Errors / failures / changes of approach

(to be appended at the end)

## Workflow summary (appended at end)

1. Listed `input/` files; identified one usable MAF (negative HILIC, 480 rows, all sample columns populated) and two empty reverse-phase MAFs (negative RP: 601 rows, all empty; positive RP: 743 rows, all empty).
2. Parsed `s_MTBLS15833.txt`: WT1–6 = Zeb1 fl/fl (n=6), KO1–9 = Zeb1 cKO (n=9), QC01–03 excluded (no genotype).
3. Identified target rows in the usable MAF by exact metabolite_identification match: glucose-6-phosphate (HMDB0001401), fructose-6-phosphate (HMDB0000124), phosphoenolpyruvate (HMDB0000263), plus fructose-1,6-bisphosphate-like species (84951), 3-phosphoglyceric acid (HMDB0060180), and glucose (HMDB0304632) as additional context.
4. Applied per-sample median normalization across all 480 detected rows per sample, log2 transform with pseudo-count = 0.5 × min positive normalized intensity = 0.001055.
5. Welch's two-sample t-test (KO vs control) with BH-FDR across the 6 tested metabolites.
6. Results (all q < 0.001): every glycolytic intermediate is HIGHER in KO — glucose-6-P +2.76 (~6.7×), fructose-6-P +2.31 (~5.0×), PEP +1.07 (~2.1×), fructose-1,6-BP-like +4.05 (~16.9×), 3-PG +1.32 (~2.5×), glucose +3.30 (~9.7×).
7. Wrote answer.csv and report.md.

### Errors / failures / changes of approach

- The Python analysis script ran end-to-end and wrote results/answer.csv correctly. A separate JSON sidecar dump failed on a numpy bool (not JSON serializable); the sidecar was discarded and not needed — answer.csv and report.md are the required artifacts. No analysis re-run was necessary.
- The two reverse-phase MAFs have assignments/identification fields but contain zero abundance values across every WT/KO/QC column, so they are non-usable for statistics. They were excluded, not substituted.
- BH correction is important in the script (cumulative-min-from-the-end); all p-values are far below threshold regardless.
- No errors during the actual t-test or normalization.
