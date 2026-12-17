# Models and Tools

This document lists the core software tools, packages, and statistical methods used in the **Metabolomics_analysis** environment.

## Core Languages & Runtimes
- **Python 3** — primary scripting and data-processing runtime
- **R** — used for multivariate metabolomics modeling (`ropls` OPLS-DA / PLS-DA)

## Python Packages
- `pandas` — tabular data manipulation and MAF/ISA-Tab parsing
- `numpy` — numerical operations and log2 transformations
- `scipy` — statistical hypothesis testing (t-tests, Mann-Whitney U, Wilcoxon)
- `statsmodels` — multiple-testing correction (Benjamini-Hochberg FDR)

## R Packages
- `ropls` — Orthogonal Partial Least Squares Discriminant Analysis (OPLS-DA) and VIP scoring (used in Task 1b)

## Data Formats & Standards
- **ISA-Tab** (`i_Investigation.txt`, `s_*.txt`, `a_*.txt`) — MetaboLights study metadata
- **MAF** (`*_v2_maf.tsv`) — Metabolite Assignment File feature/intensity matrices
- **CSV / TSV / Markdown** — standardized task outputs (`all_metabolites.csv`, `differential_metabolites.csv`, `report.md`, `run_log.md`)
