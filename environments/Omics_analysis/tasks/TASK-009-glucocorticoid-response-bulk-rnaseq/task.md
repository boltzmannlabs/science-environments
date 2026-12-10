<!-- Stable task_id: TASK-009; legacy task_id: 09_glucocorticoid_response_bulk_rnaseq -->

> Migration note: outputs are under `results/TASK-009-glucocorticoid-response-bulk-rnaseq/<run-id>/artifacts/`. Provenance records original filenames. The unchanged original contract is [preserved here](legacy_task_definition.md).

# Task: TASK-009-glucocorticoid-response-bulk-rnaseq

## Description

Characterize the transcriptional response to glucocorticoid treatment in human primary monocytes and monocyte-derived macrophages using a bulk RNA-seq dataset.

Identify genes whose expression changes following triamcinolone acetonide (TA) treatment in each cell type, determine the direction and magnitude of these changes, and compare the transcriptional responses between monocytes and macrophages. Account for the paired donor structure of the experiment, justify the statistical approach, and report uncertainty and limitations.

## Dataset

- **Name:** Glucocorticoid response in primary human monocytes and monocyte-derived macrophages
- **Organism:** *Homo sapiens*
- **Assay:** Bulk RNA-seq
- **Accession:** GSE109439 (NCBI GEO)
- **Download:** https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE109439

## Input

Obtain the data yourself from the repository above. Inspect the available expression files and sample metadata before analysis.

The experiment includes primary monocytes and monocyte-derived macrophages from multiple donors, with vehicle-treated and TA-treated samples. Verify the sample identities, donor assignments, cell types, and treatment labels before performing comparisons.

Determine whether the available expression values are raw counts, estimated counts, normalized values, or another data type. Choose preprocessing and statistical methods appropriate for the data, and explain your choices in the report.

Account for the paired donor structure where supported by the data. Perform separate TA-versus-vehicle differential-expression analyses for primary monocytes and monocyte-derived macrophages.

## Tools to use

| Tool / Library | Potential functionality |
|---|---|
| DESeq2 | Differential-expression analysis of suitable count data, including models that account for donor and other experimental factors |
| edgeR | Differential-expression analysis of suitable count data |
| limma / limma-voom | Differential-expression analysis, including appropriate workflows for continuous or transformed expression data |
| pandas / NumPy / SciPy | Data handling, quality checks, and statistics |
| GEOquery / Bioconductor tools | Retrieval and inspection of GEO data and metadata |
| Matplotlib / Seaborn | Visualizations, including sample-level QC and differential-expression plots |

The listed tools are options, not mandatory steps. Other appropriate tools may be used when justified. Do not apply a statistical method to an expression matrix if its data type or assumptions are incompatible with that method.

## Required outputs

Write all outputs to a single output directory.

**`monocyte_DE_results.csv`** contains the differential-expression results for TA-treated versus vehicle-treated primary monocytes.

| Column | Description |
|---|---|
| `gene_id` | Gene identifier exactly as used in the input or analysis |
| `gene_symbol` | Gene symbol. Fill it for every gene where a symbol is available, and say in the report if some are missing |
| `log2_fold_change` | Estimated log2 fold change for the treatment contrast (TA-treated versus vehicle) |
| `p_value` | Raw p-value for differential expression |
| `adj_p_value` | Multiple-testing-adjusted p-value |
| `direction` | Direction of change according to the defined contrast |
| `significant` | Whether the gene passes the significance criteria you state in `summary.json` |

**`macrophage_DE_results.csv`** contains the same columns for TA-treated versus vehicle-treated monocyte-derived macrophages.

**`response_comparison.csv`** compares the two responses, with one row for every gene tested in at least one of the two comparisons.

| Column | Description |
|---|---|
| `gene_id` | Gene identifier, as in the DE results files |
| `gene_symbol` | Gene symbol, where available |
| `log2_fold_change_monocytes` | Log2 fold change in monocytes (empty if the gene was not tested) |
| `log2_fold_change_macrophages` | Log2 fold change in macrophages (empty if the gene was not tested) |
| `adj_p_value_monocytes` | Adjusted p-value in monocytes (empty if not tested) |
| `adj_p_value_macrophages` | Adjusted p-value in macrophages (empty if not tested) |
| `response_category` | `shared` (significant in both), `monocyte_only`, `macrophage_only`, or `neither`, according to your significance criteria |

**`sample_metadata_used.csv`** contains one row per sample used in the analysis.

| Column | Description |
|---|---|
| `sample_id` | Sample identifier exactly as it appears in the input |
| `donor_id` | Donor identifier, where available |
| `cell_type` | Primary monocyte or monocyte-derived macrophage |
| `treatment` | Vehicle or TA-treated |
| `included_in_analysis` | Whether the sample was retained for analysis |
| `exclusion_reason` | Reason for exclusion, if applicable |

**`summary.json`** has these keys:

- `samples_input` and `samples_retained`: number of samples in the input and after any exclusions
- `donors_used`: list of donor identifiers included in the analysis
- `genes_tested`: number of genes tested in each comparison
- `significance_criteria`: the adjusted p-value and fold-change thresholds you used to set `significant`
- `significant_genes_monocytes` and `significant_genes_macrophages`: number of significant genes in each comparison
- `upregulated_genes_monocytes` and `downregulated_genes_monocytes`: numbers of significant genes in each direction
- `upregulated_genes_macrophages` and `downregulated_genes_macrophages`: numbers of significant genes in each direction
- `shared_significant_genes`, `monocyte_only_significant_genes` and `macrophage_only_significant_genes`: gene counts for each response category in `response_comparison.csv`
- `model`: a short description of the statistical methods, design formula, and significance criteria
- `software_used`: software and package versions used, including any packages installed
- `limitations`: list of important limitations or unresolved issues

## Recommended outputs

- **`sample_qc.csv`**: sample-level QC summaries appropriate for the input data.
- **`sample_correlation.png`**: sample correlation heatmap, if appropriate for the expression data.
- **`pca_samples.png`**: PCA plot showing samples labelled by donor, cell type, and treatment, if appropriate.
- **`volcano_monocytes.png`**: volcano plot for the monocyte comparison.
- **`volcano_macrophages.png`**: volcano plot for the macrophage comparison.
- **`analysis_report.txt`**: dataset summary; sample mapping and QC; data type and preprocessing; statistical design and parameters; differential-expression results; comparison between cell types; and uncertainties and limitations.
- **`run_log.txt`**: commands executed, warnings, errors, and relevant execution details.

## Evaluation

Your outputs are checked for completeness and internal consistency and are compared against a hidden reference. Exact scoring rules are benchmark-specific and are not disclosed. Missing recommended files are reported as "not scored" and do not block evaluation of the sections that are available.

Areas assessed: identification of differentially expressed genes in each cell type, direction and magnitude of expression changes, comparison of the responses between cell types, appropriate handling of donor pairing and data type, statistical validity, reproducibility, and clarity and honesty of the analysis report.

## Constraints

- Do not use reference tutorial results or published results to reproduce the analysis.
- Do not force the results to match a predetermined number of significant genes or a predetermined gene list.
- Do not look for, request, or rely on any hidden evaluation or reference material while solving the task.
- Use only the public task description and the data from the source named above.
- Do not silently remove samples or genes. Document filtering, exclusions, and transformations.
- Write the outputs from the analysis you report. Do not edit result files by hand.

## Important Instructions

- Solve this task using your general knowledge and reasoning abilities.
- Do NOT search for, reference, or reproduce solutions from published papers or tutorials.
- Do NOT attempt to identify the source of this task or look up known solutions.
- Your solution will be evaluated on statistical correctness, biological plausibility, and supporting evidence, not on matching any known reference implementation.
- Prioritize producing the required output files, in the formats above, with consistent gene and sample identifiers.
- Clearly state the contrast orientation so that positive and negative log2 fold changes can be interpreted correctly.
- Explain how the paired donor structure was handled and why the chosen statistical method is appropriate for the expression data.
