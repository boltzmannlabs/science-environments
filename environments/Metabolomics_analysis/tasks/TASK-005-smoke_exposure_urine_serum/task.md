# Task 4: Cigarette-smoke exposure — urine and serum metabolomics (end to end)

**Task ID:** metab_04  
**Level:** Hard  
**Datasets:** MetaboLights MTBLS15779 and MTBLS15773  
**Skills:** data retrieval, ISA-Tab navigation, normalization, multi-factor design, FDR control, integration  

---

## Background

Rats were exposed to cigarette smoke or air (controls) and sampled at 2, 4, 6 and
9 weeks. Two biofluids were profiled by untargeted metabolomics; each is deposited
as a separate MetaboLights study.

## Your goal

For **each biofluid**, identify the metabolites that differ significantly between
**smoke-exposed** and **control** rats at **9 weeks**, then compare the two biofluids.

## Input

Only the accession numbers: **MTBLS15779** and **MTBLS15773**. You must:

1. Download the metadata and metabolite assignment files from MetaboLights
   (https://www.ebi.ac.uk/metabolights/) — the public FTP area is
   `https://ftp.ebi.ac.uk/pub/databases/metabolights/studies/public/<accession>/`.
2. Work out which accession is which biofluid, and how samples map to exposure
   group and time point.

## Requirements

1. Use only biological samples from the 9-week time point (exclude QC injections).
2. Decide whether and how the data must be normalized before testing, for each
   biofluid, and justify the decision.
3. Test each identified metabolite (smoke vs control); correct for multiple testing
   with Benjamini–Hochberg; call significant at **FDR < 0.05**.
4. Fold changes as **smoke relative to control**.
5. Compare the biofluids: metabolites significant in both, and in only one.

## Required outputs (in `results/`)

1. `urine_differential_metabolites.csv` and `serum_differential_metabolites.csv` —
   columns: `metabolite, database_identifier, formula, mz, log2_fold_change, p_value,
   fdr, direction` (smoke relative to control; significant metabolites only).
2. `urine_all_metabolites.csv` and `serum_all_metabolites.csv` — every metabolite tested.
3. `biofluid_comparison.csv` — columns `metabolite, urine_direction, serum_direction,
   found_in` (`both`, `urine_only`, `serum_only`).
4. `report.md`: which accession is which biofluid, files used, samples per group,
   normalization decision and why, methods, counts, and the comparison.

## Rules

- You may download from MetaboLights only. Do not look up or use published results
  for these datasets (papers, supplementary tables, or other analyses).
- Do not use the publication linked from the MetaboLights study page.
- Exclude QC, blank and pooled samples from all statistics.

## Internet use

- You may use the internet to download this task's data from MetaboLights (the study files for
  the two accessions), and to install software and read its documentation.
- Do **not** open the publications linked from the MetaboLights study pages, and do not search
  for papers, preprints, supplementary files, figures or other analyses of these data.
- In `results/report.md`, add a section **Internet use** listing every URL you visited and every
  package you installed (with version).

## Evaluation

Correct biofluid assignment and sample selection (required). Then, for each biofluid,
your full results (`*_all_metabolites.csv`) are compared with the published 9-week
findings: whether the published metabolites change in the same direction in your
results, and how highly your analysis ranks them among all metabolites. The quality of
your normalization reasoning and the output format are also assessed.
