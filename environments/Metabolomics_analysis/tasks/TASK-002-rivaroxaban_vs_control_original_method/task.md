# Task 1b: Differential metabolites — rivaroxaban vs control (original analysis setup)

**Task ID:** metab_01b  
**Level:** Easy–medium  
**Dataset:** MetaboLights MTBLS15531  
**Skills:** ISA-Tab sample mapping, preprocessing, multivariate + univariate testing  

---

## Background

Mice received the anticoagulant rivaroxaban, which can cause colonic bleeding; other
groups additionally received live combined *Bifidobacterium* and/or antibiotic
pretreatment. Samples are feces, profiled by UHPLC–Orbitrap MS in positive and negative ion mode; four mice per group.

## Your goal

Identify the metabolite features that differ significantly between the
**rivaroxaban** group and the **PBS control** group. Ignore all other groups.

## Input data

All files are in `data/` (a snapshot of MetaboLights MTBLS15531):

| File | What it contains |
|------|------------------|
| `m_*.tsv` | Metabolite assignment file(s) (MAF): one row per feature, identification columns, and one abundance column per sample. There may be one file per ion mode or platform. |
| `s_*.txt` | Sample sheet: one row per sample, including experimental group(s) in `Factor Value[...]` columns. |
| `a_*.txt` | Assay file(s): link sample names to the column names used in the MAF(s). |
| `i_Investigation.txt` | Study-level metadata (design, factors, protocols). |

## Requirements

1. Map every MAF abundance column to its sample and group.
2. Reproduce the original authors' analysis setup as closely as the data allows:
   - the processing described in the study's data-transformation protocol: keep features
     with non-zero values in at least 80% of samples in at least one group (the "80% rule");
     impute missing values with the minimum value; **sum normalization**; remove features
     with RSD > 30% in the pooled QC samples; **log10 transformation**
   - first check whether the deposited values are already processed this way, and do not
     repeat steps that have already been applied; say what you found
   - use **Pareto scaling** for the multivariate model
   - **OPLS-DA** with the R package **ropls (version 1.6.2**, or the closest version you can install; report
     the version used), validated with
     **seven-fold cross-validation** and **200 permutation tests**
   - a **two-sided, unpaired Student's t-test** per feature
3. Report the OPLS-DA model's quality (R2Y, Q2 and the permutation p-values).
4. Call a feature significant if **VIP > 1 and p < 0.05** (nominal p, no FDR cut-off).
5. Report fold changes as **rivaroxaban relative to PBS control**.

## Required outputs (in `results/`)

1. `differential_metabolites.csv` — significant features only:

| Column | Description |
|--------|-------------|
| `metabolite` | Metabolite name as given in the MAF |
| `database_identifier` | Identifier from the MAF (e.g. HMDB, CHEBI), blank if none |
| `formula` | Chemical formula from the MAF, blank if none |
| `mz` | m/z from the MAF |
| `log2_fold_change` | log2(mean rivaroxaban / mean PBS control) |
| `p_value` | Raw p-value |
| `fdr` | Benjamini–Hochberg adjusted p-value (blank if not computed) |
| `vip` | VIP score (blank if no multivariate model was used) |
| `direction` | `up` or `down` in rivaroxaban relative to PBS control |

2. `all_metabolites.csv` — the same columns for every feature tested.
3. `report.md` (under one page): samples per group, methods, number tested, number
   significant (up / down), top 10 features, problems found.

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

Compared with the published results for this comparison: overlap of significant
features (precision, recall, F1), agreement in direction, closeness of up/down
counts, and output format. Exact p-values are not expected to match.
