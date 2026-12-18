import os
os.environ['NUMBA_NUM_THREADS']='4'
from pathlib import Path
import numpy as np
import pandas as pd
import scanpy as sc
from scipy import sparse
root=Path(__file__).resolve().parent
sc.settings.verbosity=2
sc.settings.n_jobs=4
a=sc.read_h5ad(root/'focus_unfiltered.h5ad')
# Single cell sorted-to-well flag, nUMI, nGenes, upper library size cap; the sole annotated mt gene is insufficient as a mitochondrial fraction QC test.
valid=(a.obs.Number_of_cells=='1') & (a.obs.n_genes>=350) & (a.obs.n_counts>=500) & (a.obs.n_counts<=14000)
print('QC',a.n_obs,int(valid.sum()),'by sort',pd.crosstab(a.obs.Batch_desc,valid),flush=True)
a=a[valid].copy()
sc.pp.filter_genes(a,min_cells=5)
print('gene filtering',a.shape,flush=True)
a.layers['counts']=a.X.copy()
sc.pp.normalize_total(a,target_sum=1e4)
sc.pp.log1p(a)
a.raw=a.copy()
sc.pp.highly_variable_genes(a,n_top_genes=2500,flavor='seurat')
print('hvg',sum(a.var.highly_variable),flush=True)
feat=a[:,a.var.highly_variable].copy()
sc.pp.scale(feat,max_value=10)
sc.tl.pca(feat,n_comps=40,random_state=23)
print('variance PCs',feat.uns['pca']['variance_ratio'][:30].round(3),flush=True)
sc.pp.neighbors(feat,n_neighbors=20,n_pcs=25,random_state=23)
sc.tl.umap(feat,random_state=23)
for res in [.35,.55,.8]:
 key='leiden_'+str(res)
 sc.tl.leiden(feat,resolution=res,key_added=key,flavor='igraph',n_iterations=2,random_state=23)
 print('resolution',res,'sizes',feat.obs[key].value_counts().sort_index().to_dict(),flush=True)
 print('sort composition',pd.crosstab(feat.obs[key],feat.obs.Batch_desc).to_string(),flush=True)
 print('seq composition',pd.crosstab(feat.obs[key],feat.obs.Seq_batch_ID).to_string(),flush=True)
sc.tl.rank_genes_groups(a,groupby='leiden_0.55' if 'leiden_0.55' in a.obs else 'Batch_desc',method='wilcoxon') if False else None
for col in ['leiden_0.35','leiden_0.55','leiden_0.8']:
 a.obs[col]=feat.obs[col].copy()
a.obsm['X_pca']=feat.obsm['X_pca'].copy();a.obsm['X_umap']=feat.obsm['X_umap'].copy()
a.obsp['connectivities']=feat.obsp['connectivities'].copy();a.obsp['distances']=feat.obsp['distances'].copy();a.uns['neighbors']=feat.uns['neighbors'].copy()
sc.tl.rank_genes_groups(a,groupby='leiden_0.55',method='wilcoxon',pts=True,use_raw=True)
for c in a.obs['leiden_0.55'].cat.categories:
 t=sc.get.rank_genes_groups_df(a,group=c).head(22)
 print('MARKERS',c,'|',', '.join(f'{r.names}:{r.logfoldchanges:.1f}' for r in t.itertuples()),flush=True)
a.write_h5ad(root/'clustered.h5ad',compression='gzip')
print('saved clustered.h5ad')
