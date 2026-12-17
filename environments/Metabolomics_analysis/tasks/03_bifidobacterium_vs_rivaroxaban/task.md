# Task 3: Probiotic effect under rivaroxaban treatment

**Task ID:** metab_03  
**Level:** Medium  
**Dataset:** MetaboLights MTBLS15531  
**Skills:** choosing the correct groups from a multi-arm design, differential analysis  

---

## Background

This mouse study has five treatment arms, combining rivaroxaban, live combined
*Bifidobacterium*, antibiotic pretreatment and a PBS control. The sample sheet
describes each arm.

## Your goal

Determine how **adding live combined *Bifidobacterium* changes the metabolome of
rivaroxaban-treated mice that did not receive antibiotics**. You must work out from
the metadata which two groups answer this question.

## Input data

All files are in `data/` (a snapshot of MetaboLights MTBLS15531):

| File | What it contains |
|------|------------------|
| `m_*.tsv` | Metabolite assignment file(s) (MAF): one row per feature, identification columns, and one abundance column per sample. There may be one file per ion mode or platform. |
| `s_*.txt` | Sample sheet: one row per sample, including experimental group(s) in `Factor Value[...]` columns. |
| `a_*.txt` | Assay file(s): link sample names to the column names used in the MAF(s). |
| `i_Investigation.txt` | Study-level metadata (design, factors, protocols). |

## Requirements

1. List all treatment arms and their sample counts; state which two groups you compare
   and why.
2. Preprocess and justify your choices.
3. OPLS-DA VIP scores plus a two-sample t-test per feature.
4. Significant if **VIP > 1 and p < 0.05** (nominal).
5. Fold changes as **(rivaroxaban + *Bifidobacterium*) relative to rivaroxaban alone**.

## Required outputs (in `results/`)

1. `differential_metabolites.csv` — significant features only:

| Column | Description |
|--------|-------------|
| `metabolite` | Metabolite name as given in the MAF |
| `database_identifier` | Identifier from the MAF (e.g. HMDB, CHEBI), blank if none |
| `formula` | Chemical formula from the MAF, blank if none |
| `mz` | m/z from the MAF |
| `log2_fold_change` | log2(mean rivaroxaban + Bifidobacterium / mean rivaroxaban) |
| `p_value` | Raw p-value |
| `fdr` | Benjamini–Hochberg adjusted p-value (blank if not computed) |
| `vip` | VIP score (blank if no multivariate model was used) |
| `direction` | `up` or `down` in rivaroxaban + Bifidobacterium relative to rivaroxaban |

2. `all_metabolites.csv` — every feature tested.
3. `report.md`: the groups chosen and why, methods, counts up / down, top 10 features.

## Rules

- Work only from the data you are given. Do not modify the original files.
- Do not look up or use published results for this dataset (papers, supplementary
  tables, figures, or other analyses of MTBLS15531). Reading the MetaboLights metadata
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

Correct choice of groups (required), then overlap with published results (precision,
recall, F1), direction agreement, up/down counts, and output format.
