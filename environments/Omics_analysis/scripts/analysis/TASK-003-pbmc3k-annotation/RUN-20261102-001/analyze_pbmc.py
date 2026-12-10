import scanpy as sc
import numpy as np
import pandas as pd
from scipy import sparse
from pathlib import Path
import os
p=Path(os.environ.get('OMICS_INPUT_FILE', 'inputs/clustered.h5ad'))
a=sc.read_h5ad(p)
a.obs['cluster_id']=a.obs['cluster_id'].astype(str).astype('category')
sc.tl.rank_genes_groups(a,groupby='cluster_id',method='wilcoxon',reference='rest',use_raw=False,n_genes=75,pts=True, tie_correct=True)
allr=[]
panel=('CD3D CD3E CD3G TRAC CD2 IL7R CCR7 LTB TCF7 LEF1 MAL CD4 CD8A CD8B GZMK GZMB GNLY NKG7 PRF1 KLRD1 FCGR3A TYROBP XCL1 XCL2 NCAM1 MS4A1 CD79A CD79B CD19 CD74 HLA-DRA IGHD IGHM TCL1A CD27 MZB1 JCHAIN SDC1 IRF4 XBP1 LST1 LYZ S100A8 S100A9 FCN1 CD14 VCAN LGALS3 MS4A7 FCGR3B FCER1A CLEC10A CD1C CST3 CLEC9A LILRA4 GZMB IRF7 PPBP PF4 GP9 ITGA2B HBB HBA1 HBA2 AHSP MKI67 TOP2A TUBB1 IFIT1 ISG15 MX1') .split()
genes=[g for g in panel if g in a.var_names]
x=a.X.tocsr() if sparse.issparse(a.X) else np.asarray(a.X)
for c in a.obs['cluster_id'].cat.categories:
 r=sc.get.rank_genes_groups_df(a,group=c)
 r=r.assign(cluster_id=c)
 allr.append(r)
 print('\nCLUSTER',c,'N',sum(a.obs.cluster_id==c))
 print('TOP:', ' / '.join(f'{row.names}({row.logfoldchanges:.1f},p={row.pvals_adj:.1g},in={row.pct_nz_group:.0%},out={row.pct_nz_reference:.0%})' for row in r.head(22).itertuples()))
 m=(a.obs['cluster_id']==c).to_numpy()
 idx=a.var_names.get_indexer(genes)
 mat=x[m,:][:,idx]
 avg=np.asarray(mat.mean(axis=0)).ravel()
 fraction=np.asarray((mat>0).mean(axis=0)).ravel()
 order=np.argsort(-avg)
 print('PANEL:', ' '.join(f'{genes[j]}:{avg[j]:.2f}/{fraction[j]:.0%}' for j in order[:25]))
out=Path(os.environ.get('OMICS_OUTPUT_DIR', 'outputs/pbmc3k_annotation'))
out.mkdir(parents=True,exist_ok=True)
pd.concat(allr,ignore_index=True).to_csv(out/'differential_markers.csv',index=False)
print('\nMARKERS FILE',out/'differential_markers.csv')
