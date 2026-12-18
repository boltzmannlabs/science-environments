"""Annotate observed PBMC3K clusters from de novo marker evidence and export artifacts."""
import json
import os
from pathlib import Path
import numpy as np
import pandas as pd
import scanpy as sc
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import sparse

BASE=Path(__file__).resolve().parent
OUT=BASE/'output'
WORK=BASE/'work'
a=sc.read_h5ad(WORK/'preannotation.h5ad')
manifest=json.loads((WORK/'manifest.json').read_text())
markers=pd.read_csv(OUT/'cluster_markers.csv',dtype={'cluster_id':str})
stats=pd.read_csv(WORK/'cluster_stats.csv',dtype={'cluster_id':str}).set_index('cluster_id')
# These annotations derive from the observed marker rankings and expression panel,
# not pretrained predictions or a pre-existing PBMC3K annotation.
annotation={
 '0':('Cytotoxic CD8 T cells','resolved','CD3D, CD3E, CD8A, CD8B, CCL5, GZMK, NKG7','Subset may include other cytotoxic T phenotypes; CD8A/CD8B are not detected in every cell.'),
 '1':('IL7R+ helper-like T cells','tentative','CD3D, CD3E, IL7R, LTB, AQP3','CD4 transcripts are sparse; cannot prove all cells are CD4+ or distinguish naive from memory.'),
 '2':('B cells','resolved','MS4A1, CD79A, CD79B, CD74, TCL1A','TCL1A suggests a naive-like subset but maturation status is not independently validated.'),
 '3':('Classical monocytes','resolved','LYZ, FCN1, S100A8, S100A9, CD14','CD14 transcript dropout limits cell-level subtype certainty.'),
 '4':('Natural killer cells','resolved','GNLY, NKG7, GZMB, PRF1, FCGR3A, FGFBP2','Low CD3E can reflect background or a minority of NK/T-like cells.'),
 '5':('FCGR3A+ monocytes','resolved','FCGR3A, LST1, MS4A7, FCER1G, IFITM3','FCGR3A+ monocytes may include intermediate/nonclassical states.'),
 '6':('CCR7+ naive-like T cells','tentative','CD3D, CD3E, CCR7, SELL, TCF7, LEF1, CD27','CD4 and CD8 transcripts overlap; a single CD4/CD8 subtype is not supported.'),
 '7':('Conventional dendritic cells','tentative','FCER1A, CLEC10A, CD1C, CST3, HLA-DRA','Small cluster; monocyte/dendritic continuum and doublets cannot be fully excluded.'),
 '8':('Platelets','tentative','PPBP, PF4, SDPR, GNG11, SPARC','Very small, low-UMI cluster; possible platelet-leukocyte aggregates or ambient platelet RNA.'),
}
observed=set(a.obs.cluster_id.astype(str))
assert observed==set(annotation), (observed,set(annotation))
a.obs['cell_type']=a.obs.cluster_id.astype(str).map({k:v[0] for k,v in annotation.items()}).astype('category')
a.obs['annotation_status']=a.obs.cluster_id.astype(str).map({k:v[1] for k,v in annotation.items()}).astype('category')
assign=a.obs[['cluster_id','cell_type','annotation_status']].copy()
assign.insert(0,'cell_id',assign.index)
assign=assign.reset_index(drop=True)
assert assign.cell_id.is_unique and len(assign)==manifest['retained_cells']
assign.to_csv(OUT/'cluster_assignments.csv',index=False)
a.write_h5ad(OUT/'pbmc3k_processed.h5ad',compression='gzip')
fig,ax=plt.subplots(1,2,figsize=(16,6),constrained_layout=True)
sc.pl.umap(a,color='cluster_id',ax=ax[0],show=False,frameon=False,title='PBMC3K: Leiden clusters',size=9)
sc.pl.umap(a,color='cell_type',ax=ax[1],show=False,frameon=False,title='PBMC3K: marker-supported cell types',size=9,legend_loc='right margin')
fig.savefig(OUT/'umap_clusters.png',dpi=180,bbox_inches='tight')
plt.close(fig)
manifest['annotation_method']='manual cluster-level interpretation of observed differential expression and detection rates; no pretrained model'
manifest['annotation_counts']=a.obs.groupby(['cluster_id','cell_type','annotation_status'],observed=True).size().rename('cells').reset_index().to_dict('records')
(OUT/'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
lines=[
'PBMC 3K: de novo single-cell expression analysis',
'',
'Input: 10x Genomics filtered hg19 gene-barcode matrix from '+manifest['source_url'],
'SHA256 of downloaded archive: '+manifest['source_sha256'],
'Input was inspected before filtering: 2700 distinct cell barcodes x 32738 genes; sparse nonnegative integer-valued counts, gene symbols and Ensembl gene IDs.',
'Note: the vendor-provided matrix is already barcode-filtered, not an unfiltered droplet matrix. No independent empty-droplet identification was possible.',
'',
'Processing and provenance:',
'  Python '+manifest['python']+'; '+', '.join(k+' '+v for k,v in manifest['versions'].items())+'. Random seed 42.',
'  Cell QC: keep >=200 and <=2500 detected genes, >=500 UMIs, and <10% mitochondrial counts; these conservative bounds remove obvious extremes without discarding common low-UMI immune cells.',
'  Counts: input '+str(manifest['input_cells'])+' -> QC '+str(manifest['qc_passing_cells'])+' -> Scrublet-predicted doublets removed '+str(manifest['doublets_removed'])+' -> retained '+str(manifest['retained_cells'])+'.',
'  Doublets: Scrublet on QC-passing unnormalized counts, expected_doublet_rate=0.06, random_state=42, automatic score threshold '+str(manifest['parameters']['scrublet_threshold'])+'. Calls are predictions, not independently validated doublets; residual doublets may remain.',
'  Genes: detected in >=3 retained cells; '+str(manifest['retained_genes'])+' retained. Retained raw integer-valued counts preserved in layers["counts"].',
'  Normalize each cell to 10,000 counts and log1p in X; select 2000 highly variable genes with seurat_v3 on raw counts, keeping all retained genes in the output.',
'  PCA: 50 components from variable genes; graph 15 neighbors/30 PCs; UMAP random_state=42; Leiden resolution 0.6, igraph flavor, 2 iterations.',
'  Wilcoxon one-versus-rest marker analysis on normalized log expression, Benjamini-Hochberg-adjusted p-values; exploratory cell-level tests are not biological-replicate inference.',
'  No CellTypist model was downloaded or used; annotations are cluster-level hypotheses based on markers observed in this dataset, not validated ground truth.',
'',
'Cluster-level annotations and observed marker evidence (differential log2 fold change and adjusted p-value):',
]
for cl,(label,status,genes,note) in annotation.items():
    row=stats.loc[cl]
    lines.append(f'  Cluster {cl}: {label} [{status}], n={int(row.n_cells)}; median genes={row.median_genes:.0f}, UMIs={row.median_umi:.0f}, mitochondrial %={row.median_mt:.2f}, Scrublet score={row.median_doublet_score:.3f}.')
    ev=[]
    for gene in genes.split(', '):
        hit=markers[(markers.cluster_id==cl)&(markers.gene==gene)]
        if len(hit):
            r=hit.iloc[0]
            ev.append(f'{gene} (log2FC {r.logfoldchange:.2f}; FDR {r.p_value_adj:.2g}; detected {r.pct_nz_group:.0%} vs {r.pct_nz_reference:.0%} other cells)')
    lines.append('    Evidence: '+'; '.join(ev)+'.')
    lines.append('    Uncertainty: '+note)
lines += ['',
'Interpretation caveats: markers and cell-type labels are descriptive, not causal findings. Sparse 3-prime RNA counts create dropouts; CD4/CD8 assignments, especially for cluster 6, and platelet/immune aggregates require orthogonal validation. Small populations (7, 8) are particularly sensitive to clustering/QC parameters. The matrix contains one sample without donor replicates; no donor-level differential-expression inference or independent annotation validation was performed.',
'Output semantics: cluster_assignments.csv contains only retained original cell barcodes; marker statistics refer to clusters, not individual-cell certainty. The plotted embedding is descriptive, not proof of discrete biological states.',
'']
(OUT/'Analysis report.txt').write_text('\n'.join(lines))
# Read back deliverables and check cross-file consistency, matrix and annotations.
b=sc.read_h5ad(OUT/'pbmc3k_processed.h5ad')
c=pd.read_csv(OUT/'cluster_assignments.csv',dtype={'cell_id':str,'cluster_id':str})
assert b.n_obs==len(c)==manifest['retained_cells'] and b.n_vars==manifest['retained_genes']
assert b.obs_names.tolist()==c.cell_id.tolist()
assert b.obs.cluster_id.astype(str).tolist()==c.cluster_id.tolist()
assert b.obs.cell_type.astype(str).tolist()==c.cell_type.tolist()
assert set(c.annotation_status).issubset({'resolved','tentative','unresolved'})
assert {'counts'}.issubset(b.layers) and sparse.issparse(b.layers['counts'])
assert np.all(b.layers['counts'].data==np.floor(b.layers['counts'].data))
assert b.var.highly_variable.dtype==bool and 'X_pca' in b.obsm and 'X_umap' in b.obsm
assert len(markers)>0 and set(markers.cluster_id)==observed
print('Verified:',b.shape,'cluster counts:',c.groupby(['cluster_id','cell_type','annotation_status']).size().to_dict(),flush=True)
print('Output directory:',OUT,flush=True)
