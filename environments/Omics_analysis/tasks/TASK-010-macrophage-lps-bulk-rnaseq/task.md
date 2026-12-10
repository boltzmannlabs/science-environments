<!-- Stable task_id: TASK-010; legacy task_id: 10_macrophage_lps_bulk_rnaseq -->

> Migration note: outputs are under `results/TASK-010-macrophage-lps-bulk-rnaseq/<run-id>/artifacts/`. Provenance records original filenames. The unchanged original contract is [preserved here](legacy_task_definition.md).

# Task: TASK-010-macrophage-lps-bulk-rnaseq

## Description

Characterize the transcriptional response of primary human monocyte-derived
macrophages to lipopolysaccharide (LPS) stimulation using a bulk RNA-seq
dataset, using only the data in the accession named below.

Address these questions:

1. Which genes change after LPS, in which direction, and by how much?
2. Do the samples separate by treatment in a principal component analysis, and does the pairing by donor matter?
3. Which biological pathways or gene-set families are enriched or depleted after LPS, including inflammatory/immune and energy/metabolic processes?
4. What are the results for a set of named target genes, including whether the mRNA of SIRT1 changes?
5. Was the paired donor structure handled correctly, and is the statistical approach justified for the data type?

Report uncertainty and limitations honestly. Do not make claims that this dataset cannot support.

## Dataset

- **Name:** Bulk RNA-seq on unstimulated and LPS-stimulated human macrophages
- **Organism:** *Homo sapiens*
- **Assay:** Bulk RNA-seq
- **Accession:** GSE193336 (NCBI GEO)
- **Download:** https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE193336
- **Design:** Macrophages derived from four healthy donors were left unstimulated
  or stimulated with 50 ng/mL LPS for 24 hours. Each donor contributes one
  unstimulated and one LPS-treated sample.

## Input

Obtain the data yourself from the repository above. Inspect the available
expression files and sample metadata before analysis.

1. Verify sample identities, donor assignments, treatment labels, and replicate
   structure. Check that the number of samples and the donor/treatment layout
   match the design above, and report any discrepancy.
2. Verify what type of expression values the file contains (raw counts,
   estimated counts, normalized values, or another type) and explain the
   preprocessing and statistical methods you chose for that data type.
3. Account for the paired donor structure.
4. Perform an LPS-treated-versus-unstimulated differential-expression analysis.
5. Perform a pathway or gene-set analysis and a principal component analysis.

## Tools to use

| Tool / Library | Potential functionality |
|---|---|
| DESeq2 / PyDESeq2 | Differential-expression analysis of suitable count data, including paired donor designs |
| edgeR | Differential-expression analysis of suitable count data |
| limma / limma-voom | Differential-expression analysis, including appropriate workflows for transformed expression data |
| pandas / NumPy / SciPy | Data handling, quality checks, and statistics |
| GEOquery / Bioconductor tools | Retrieval and inspection of GEO data and metadata |
| clusterProfiler / fgsea / gseapy | Pathway or gene-set enrichment analysis |
| Matplotlib / Seaborn | Visualizations, including sample-level QC and differential-expression plots |

The listed tools are options, not mandatory steps. Other appropriate tools may
be used when justified. Do not apply a statistical method to an expression
matrix if its data type or assumptions are incompatible with that method.

## Required outputs

Write all outputs to a single output directory.

### `deg_results.csv`

One row for every gene tested.

| Column | Description |
|---|---|
| `gene_id` | Gene identifier exactly as used in the input or analysis |
| `gene_symbol` | Gene symbol, where available (see "Gene symbols" below) |
| `log2_fold_change` | log2 fold change, LPS-treated relative to unstimulated; positive means higher expression after LPS |
| `p_value` | Unadjusted p-value |
| `adj_p_value` | Multiple-testing-adjusted p-value |
| `direction` | `up` or `down`, according to the sign of `log2_fold_change` |
| `significant` | `True` or `False`: whether the gene passes the significance criteria stated in `summary.json` |

### `sample_metadata_used.csv`

One row per sample used in the analysis.

| Column | Description |
|---|---|
| `sample_id` | Sample identifier exactly as it appears in the input |
| `donor_id` | Donor identifier |
| `treatment` | `unstimulated` or `LPS_treated` |
| `included_in_analysis` | Whether the sample was retained for analysis |
| `exclusion_reason` | Reason for exclusion, if applicable |

### `pca_coordinates.csv`

One row per sample used in the PCA.

| Column | Description |
|---|---|
| `sample_id` | Sample identifier |
| `donor_id` | Donor identifier |
| `treatment` | `unstimulated` or `LPS_treated` |
| `PC1`, `PC2`, `PC3` | Sample coordinates on the first three principal components |

State the transformation and the genes used for the PCA in `summary.json`.

### `gsea_pathways.csv`

Results of your pathway or gene-set analysis. State the method, the gene-set
collection(s), and the ranking or test statistic in `summary.json`.

| Column | Description |
|---|---|
| `pathway` | Gene-set name |
| `collection` | Gene-set collection (for example GO biological process, Hallmark, Reactome, KEGG) |
| `gene_set_size` | Number of genes of the set that were in the analysis |
| `nes` | Normalized enrichment score or equivalent signed score; positive means higher after LPS |
| `p_value` | Unadjusted p-value |
| `adj_p_value` | Multiple-testing-adjusted p-value |
| `direction` | `enriched` or `depleted` after LPS |

Include the tested gene sets, not only the significant ones.

### `target_gene_results.csv`

One row for each target gene below.

| Column | Description |
|---|---|
| `gene_id` | Gene identifier |
| `gene_symbol` | Gene symbol |
| `log2_fold_change` | log2 fold change for LPS versus unstimulated |
| `p_value` | Unadjusted p-value |
| `adj_p_value` | Multiple-testing-adjusted p-value |
| `direction` | `up` or `down` |
| `significant` | Whether the gene passes your significance criteria |
| `status` | `tested`, `filtered_out`, or `not_detected` |

Target genes (symbol, Ensembl gene ID):

| Symbol | Ensembl gene ID |
|---|---|
| `HIF1A` | ENSG00000100644 |
| `SLC2A3` | ENSG00000059804 |
| `SLC2A6` | ENSG00000160326 |
| `ACOD1` | ENSG00000102794 |
| `NCF1` | ENSG00000158517 |
| `NCF2` | ENSG00000116701 |
| `NCF4` | ENSG00000100365 |
| `SIRT1` | ENSG00000096717 |

Match target genes by Ensembl gene ID. If an ID is absent from the data, set
`status` to `not_detected`; if it was removed by your filtering, set it to
`filtered_out`.

For genes whose status is not `tested`, leave the numeric columns empty and
explain in the report. In the report, state whether each target gene's mRNA
changed, and distinguish "no significant change detected" from "no change".

### `summary.json`

The JSON file must contain these keys:

- `samples_input`, `samples_retained`: counts of samples
- `donors_used`: list of donor identifiers
- `data_used`: the files used and the data type found
- `data_checks`: an object with `data_type_found` (what the values are, for
  example integer counts, non-integer estimated counts, or normalized values),
  `values_are_integers` (true or false), `sample_layout_matches_design` (true
  or false), and `handling` (how any data-type issue was handled, or "none
  needed")
- `genes_tested`: number of genes tested
- `significance_criteria`: the adjusted p-value and any fold-change thresholds
  used to set `significant`
- `significant_genes`, `upregulated_genes`, `downregulated_genes`: counts
- `top_induced_genes` and `top_repressed_genes`: lists of the 20 most
  strongly up and down `gene_id`s among significant genes, ordered by
  `log2_fold_change`
- `target_gene_results`: a list of objects with the same fields as
  `target_gene_results.csv`
- `pca`: transformation and genes used, variance explained by PC1 and PC2, and
  one sentence stating whether treatments separate and along which component
- `pathway_analysis`: method, collection(s), and ranking or test statistic
- `model`: statistical methods and design formula, including how the donor
  pairing was handled
- `pairing_effect`: an object comparing the analysis with the donor term to the
  same analysis without it, with `significant_with_donor_term` and
  `significant_without_donor_term` (counts of significant genes under your
  criteria) and `statement` (one sentence on whether, and how, accounting for
  the donor pairing changed the results)
- `software_used`: software and package versions, including any packages
  installed
- `limitations`: list of important limitations or unresolved issues

## Gene symbols

Fill `gene_symbol` for every gene where a symbol is available from the input
files. If the input identifies genes only by another identifier, map them using
a documented source that you can access, and state the source and the number
of unmapped genes in the report. If you cannot map any, leave the symbols empty
and match the target genes by the identifiers you can use, and say how.

## Recommended outputs

- `qc_pca_plot.png`: PCA plot labelled by donor and treatment.
- `sample_correlation.png`: Sample correlation heatmap, if appropriate.
- `volcano_plot.png`: Volcano plot for the LPS-versus-unstimulated comparison.
- `analysis_report.txt`: Dataset summary; sample mapping and QC; data type and
  preprocessing; statistical design and parameters; differential-expression
  results; pathway analysis; target-gene results; main findings; and
  uncertainties and limitations.
- `run_log.txt`: Commands executed, warnings, errors, and relevant execution
  details.

## Evaluation

Your outputs are checked for completeness and internal consistency and are
compared against a hidden reference. Exact scoring rules are benchmark-specific
and are not disclosed. Missing recommended files are reported as "not scored"
and do not block evaluation of the sections that are available.

Areas assessed: the direction and size of expression changes, sample
separation, pathway-level findings, target-gene results, appropriate handling of
donor pairing and data type, statistical validity, reproducibility, and the
clarity and honesty of the analysis report.

## Constraints

- Do not use reference tutorial results or published results to reproduce the
  analysis.
- Do not force the results to match a predetermined number of significant genes,
  gene list, or pathway direction.
- Do not look for, request, or rely on any hidden evaluation or reference
  material while solving the task.
- Use only the public task description and the data from the source named above.
- Do not silently remove samples or genes. Document filtering, exclusions, and
  transformations.
- Write the outputs from the analysis you report. Do not edit result files by
  hand.

## Important Instructions

- Solve this task using your general knowledge and reasoning abilities.
- Do NOT search for, reference, or reproduce solutions from published papers or
  tutorials.
- Do NOT attempt to identify the source of this task or look up known solutions.
- Your solution will be evaluated on correctness, biological plausibility, and
  supporting evidence, not on matching any known reference implementation.
- Prioritize producing the required output files, in the formats above, with
  consistent gene and sample identifiers.
- Clearly state the contrast orientation so that positive and negative log2 fold
  changes can be interpreted correctly.
- Explain how the paired donor structure was handled and why the chosen
  statistical method is appropriate for the expression data.
