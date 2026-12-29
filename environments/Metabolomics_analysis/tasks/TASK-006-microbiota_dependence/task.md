# Task 5: Is the probiotic effect microbiota-dependent?

**Task ID:** metab_05  
**Level:** Medium  
**Dataset:** MetaboLights MTBLS15531  
**Skills:** multiple comparisons, set logic, biological interpretation  

---

## Background

In this mouse study, some animals received antibiotics before rivaroxaban, depleting
their gut bacteria. Comparing the effect of live combined *Bifidobacterium* with and
without antibiotic pretreatment shows which metabolic effects depend on the resident
gut microbiota.

## Your goal

Find which *Bifidobacterium*-induced metabolite changes **depend on an intact gut
microbiota**.

## Input data

All files are in `data/` (a snapshot of MetaboLights MTBLS15531):

| File | What it contains |
|------|------------------|
| `m_*.tsv` | Metabolite assignment file(s) (MAF): one row per feature, identification columns, and one abundance column per sample. There may be one file per ion mode or platform. |
| `s_*.txt` | Sample sheet: one row per sample, including experimental group(s) in `Factor Value[...]` columns. |
| `a_*.txt` | Assay file(s): link sample names to the column names used in the MAF(s). |
| `i_Investigation.txt` | Study-level metadata (design, factors, protocols). |

## Requirements

1. Run two comparisons with the same method:
   - **A:** rivaroxaban + *Bifidobacterium* vs rivaroxaban (no antibiotics)
   - **B:** antibiotics + rivaroxaban + *Bifidobacterium* vs antibiotics + rivaroxaban
2. For each: OPLS-DA VIP plus t-test; significant if **VIP > 1 and p < 0.05**.
3. Classify every feature significant in at least one comparison:
   - `microbiota_dependent`: significant in A, not in B
   - `shared`: significant in both, same direction
   - `antibiotic_only`: significant in B, not in A
   - `discordant`: significant in both, opposite directions

## Required outputs (in `results/`)

1. `comparison_A.csv` and `comparison_B.csv` — significant features with
   `metabolite, database_identifier, log2_fold_change, p_value, vip, direction`.
2. `classification.csv` — `metabolite, direction_A, direction_B, category`.
3. `report.md`: methods, counts per category, and a short interpretation (3–5 sentences).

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

Agreement of each comparison with the published results, and of the category
assignments with categories derived from the published comparisons; correctness of
the interpretation; output format.
