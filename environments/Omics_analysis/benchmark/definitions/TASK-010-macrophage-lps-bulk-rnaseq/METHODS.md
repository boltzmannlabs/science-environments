# macrophage_lps_bulk_rnaseq: scoring methods

One score from 0 to 1: the equal-weight mean of 6 items, with a sensitivity range (each item doubled in turn). No pass/fail. Not averaged with other tasks. If two runs' ranges overlap, do not call the difference real.

## Items
1. internal_consistency: share of 18 checks passed (columns, direction vs sign, `significant` vs stated criteria, summary.json counts and top-20 lists vs deg_results.csv, target rows, 8-sample / 4-donor balanced design, PCA and pathway files, required summary keys).
2. data_and_design_check: the run must state that the values are not all integers (the GEO file labelled "Raw_Count" has fractional values), describe them as fractional/estimated, not call them raw integer counts, confirm 8 samples and 4 donors, and state how it handled the data type.
3. classical_lps_genes: IL1B, CXCL8, NFKBIA, TNF, IL6 up after LPS (by Ensembl ID); significance required for IL1B, CXCL8 and NFKBIA only. Source: general LPS biology, not the paper.
4. target_genes: ACOD1, HIF1A, SLC2A3, SLC2A6 up and significant (FDR < 0.05); SIRT1 not strongly changed (FDR >= 0.05 or |log2FC| < log2(1.5)). Source: paper Fig 8 and Fig S3.
5. pathway_families: OXPHOS / electron transport depleted; TLR / innate immune (inflammatory response, TNF via NFkB, interferon gamma response) enriched. Sign and FDR < 0.05 on any matching set. Source: paper Fig 6.
6. pca_separation: LPS and unstimulated samples separate along PC1 or PC2 with the same direction in all four donor pairs, from pca_coordinates.csv. Source: paper Fig 6a.

## Reported, not scored
NCF1/NCF2/NCF4 direction (paper: "partially confirmed"; in the data NCF2 goes down), ROS family (Hallmark has no ROS-metabolism set; paper used GO), number of significant genes, SIRT1 IPA inhibition, gene_symbol filling, report quality.

## Not used
The paper gives no gene-level table for this dataset, so there is no ranked gene-level comparison. A comparison with an independently run reference analysis and a check of the agent's pairing-effect claim were considered and left out.

## Targets and IDs
Ensembl IDs were verified against the count file and Ensembl REST (13 genes). ACOD1 is ENSG00000102794.

## Usage
python3 -I scripts/score_lps.py deg_results.csv sample_metadata_used.csv pca_coordinates.csv gsea_pathways.csv summary.json OUT.json

## Known limits
Qualitative reference, so the task saturates for careful runs. Results depend on four donors. Pathway items depend on the collection the run chooses.
