# Task 10: Glycolytic intermediates in Zeb1 knockout hearts

**Task ID:** metab_10  
**Level:** Medium  
**Dataset:** MetaboLights MTBLS15833  
**Skills:** finding the usable data among several files, targeted testing, pathway interpretation

---

## Background

ZEB1 is a transcription factor. This study profiled hearts from cardiomyocyte-specific
Zeb1 knockout mice (cKO) and floxed controls (fl/fl) with several LC-MS methods; each
method has its own metabolite assignment file (MAF).

## Your goal

Determine how the **upstream intermediates of glycolysis** change in **Zeb1 knockout**
hearts compared with controls, and what this suggests about glycolytic flux.

## Input data

All files are in `data/` (a snapshot of MetaboLights MTBLS15833):

| File | What it contains |
|------|------------------|
| `m_*.tsv` | Metabolite assignment files (MAFs), one per LC-MS method: identification columns and one column per sample. |
| `s_*.txt` | Sample sheet: one row per sample, with genotype in `Factor Value[...]`. |
| `a_*.txt` | Assay files: link sample names to the column names used in the MAFs. |
| `i_Investigation.txt` | Study-level metadata. |

## Requirements

1. Check every MAF for usable abundance values, and report which files you can use.
2. Find these metabolites in the usable data and report the identifiers you used:
   **glucose-6-phosphate**, **fructose-6-phosphate** and **phosphoenolpyruvate**.
   Report any other glycolytic intermediates you can test as well.
3. Map samples to genotype; preprocess and justify your choices.
4. Test each metabolite (fold change as knockout relative to control).
5. Conclude whether upstream glycolytic intermediates are higher, lower or unchanged in
   the knockout, and what that pattern suggests (2–4 sentences).

## Required outputs (in `results/`)

1. `answer.csv` — one row per metabolite: `metabolite, database_identifier, maf_file,
   log2_fold_change, p_value, direction, conclusion`, where `conclusion` is `higher`,
   `lower` or `no significant difference`.
2. `report.md`: which MAFs were usable and why, samples per group, preprocessing, test
   used, results, and your interpretation.

## Rules

- Work only from the files in `data/`. Do not modify them.
- Do not look up or use published results for this dataset (papers, supplementary
  tables, figures, or other analyses of MTBLS15833).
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

Agreement of your conclusion for each of the three named metabolites (direction and
significance) with the published finding; correct identification of the usable data;
soundness of the analysis and interpretation; output format.
