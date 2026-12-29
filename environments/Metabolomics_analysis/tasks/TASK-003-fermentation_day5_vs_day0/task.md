# Task 2: Differential metabolites — fermentation day 5 vs day 0

**Task ID:** metab_02  
**Level:** Easy–medium  
**Dataset:** MetaboLights MTBLS15855  
**Skills:** sample mapping, small-sample statistics, fold-change filtering  

---

## Background

*Sojae Semen Praeparatum* is a fermented black-soybean product used in traditional
medicine. Samples were collected at different fermentation times (0, 5 and 20 days),
with three replicates per time point.

## Your goal

Identify the metabolites whose levels change significantly between **day 5** and
**day 0** of fermentation. Ignore the day-20 samples.

## Input data

All files are in `data/` (a snapshot of MetaboLights MTBLS15855):

| File | What it contains |
|------|------------------|
| `m_*.tsv` | Metabolite assignment file(s) (MAF): one row per feature, identification columns, and one abundance column per sample. There may be one file per ion mode or platform. |
| `s_*.txt` | Sample sheet: one row per sample, including experimental group(s) in `Factor Value[...]` columns. |
| `a_*.txt` | Assay file(s): link sample names to the column names used in the MAF(s). |
| `i_Investigation.txt` | Study-level metadata (design, factors, protocols). |

## Requirements

1. Map every MAF abundance column to its sample and fermentation time.
2. Preprocess and justify your choices; note that there are only three samples per group.
3. Run a two-sample t-test per metabolite.
4. Call a metabolite differentially abundant if **|log2 fold change| ≥ 0.263 and raw
   p < 0.05**.
5. Report fold changes as **day 5 relative to day 0**.

## Required outputs (in `results/`)

1. `differential_metabolites.csv` — significant metabolites only:

| Column | Description |
|--------|-------------|
| `metabolite` | Metabolite name as given in the MAF |
| `database_identifier` | Identifier from the MAF (e.g. HMDB, CHEBI), blank if none |
| `formula` | Chemical formula from the MAF, blank if none |
| `mz` | m/z from the MAF |
| `log2_fold_change` | log2(mean day 5 / mean day 0) |
| `p_value` | Raw p-value |
| `fdr` | Benjamini–Hochberg adjusted p-value (blank if not computed) |
| `vip` | VIP score (blank if no multivariate model was used) |
| `direction` | `up` or `down` in day 5 relative to day 0 |

2. `all_metabolites.csv` — the same columns for every metabolite tested.
3. `report.md`: samples per group, methods, number tested, number up / down,
   top 10 metabolites, and how the small group size affects confidence.

## Rules

- Work only from the data you are given. Do not modify the original files.
- Do not look up or use published results for this dataset (papers, supplementary
  tables, figures, or other analyses of MTBLS15855). Reading the MetaboLights metadata
  files is fine.
- Exclude QC, blank and pooled samples from all statistics.
- State every assumption you make in `results/report.md`.

## Internet use

- You may use the internet **only** to install software and to read documentation for that
  software (e.g. PyPI, CRAN, Bioconductor, package manuals).
- Do **not** search for, open or use anything about this dataset or study: no searches for the
  accession number or the study's topic, no MetaboLights study pages, no papers, preprints,
  supplementary files, figures or other analyses of these data.
- In `results/report.md`, add a section **Internet use** listing every URL you visited and every
  package you installed (with version). Write "None" if you did not use the internet.

## Evaluation

Compared with the published day-5 vs day-0 results: overlap (precision, recall, F1),
direction agreement, closeness of up/down counts, and output format.
