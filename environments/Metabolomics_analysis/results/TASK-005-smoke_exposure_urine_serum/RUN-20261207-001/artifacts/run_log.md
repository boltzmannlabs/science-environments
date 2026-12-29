# Task metab_04 — run log

## Hypothesis (before analysis)
At 9 weeks of cigarette smoke exposure, smoke-exposed rats show clear shifts in urine and serum metabolomes,
with smoke-induced metabolites (oxidative/stress, inflammatory, lipid and amine metabolites altered by lung injury).
Controls should be unremarkable. Urine and serum will overlap partially but each biofluid has unique features.
Expect FDR<0.05 hits mainly among high-abundance, reproducibly detected metabolites.

## Data (downloaded from public MetaboLights FTP)
- MTBLS15779 = urine (Rattus norvegicus, BTO urine), LC-MS pos/neg reverse phase, untargeted.
- MTBLS15773 = serum (Rattus norvegicus, Serum), LC-MS pos/neg reverse phase, untargeted.
- Each: 8 groups (CT/CS x 2/4/6/9 week), n=10 per group. 9-week: 10 control + 10 smoke per polarity.
- QC: 9 technical replicates per polarity (excluded). QC names QC01-QC09.
- serum positive polarity lacks S_9w_p_1_P column (19 of 20 biological 9-week samples present).
- annotation files have empty database_identifier and chemical_formula columns (only metabolite_identification and mass_to_charge available).

## Step-by-step log
1. Located both MetaboLights FTP listings (MTBLS15779, MTBLS15773).
2. Downloaded i_Investigation.txt, s_*.txt, a_*.txt, m_*_negative_*.tsv, m_*_positive_*.tsv for both accessions (12 files).
3. Parsed i_Investigation.txt: MTBLS15779 = urine; MTBLS15773 = serum. Confirmed via Study Design Type (urine BTO vs Serum).
4. Parsed s_*.txt: 8 groups (CT/CS x 2/4/6/9 wk, n=10) + 18 QC (9 per polarity). 9-week: 20 samples per polarity (10 control + 10 smoke), except serum positive polarity smoke arm missing S_9w_p_1_P (19 total).
5. Parsed m_*.tsv: 352 neg + 684 pos urine; 269 neg + 593 pos serum; annotation files lack database_identifier/formula/smiles/inchi/database/reliability (all NaN) — only name and m/z available.
6. Decided on median-per-sample normalization (raw in, no normalization metadata), log2 transform with pseudo-count, Welch t-test smoke vs control per metabolite, BH FDR<0.05.
7. First attempt at BH normalization: bug in BH implementation and a NaN/median normalization issue (median of where(vals<=0,nan) produced NaN); fixed both, re-ran.
8. Outputs written to results/.

## Summary
- Urine: 1036 metabolites tested, 146 significant (top: Hydroxycotinine, Formyl-5-hydroxykynurenamine, Nornicotine).
- Serum: 859 metabolites tested, 32 significant (top: Cotinine, N-Acetylglutamic acid, Trimethylamine N-oxide).
- Overlap: 6 metabolites hit in both biofluids (2-Hydroxypyridine, Cotinine, L-Nicotine, Trimethylamine N-oxide, Guanidoacetic acid, Acetone cyanohydrin).
