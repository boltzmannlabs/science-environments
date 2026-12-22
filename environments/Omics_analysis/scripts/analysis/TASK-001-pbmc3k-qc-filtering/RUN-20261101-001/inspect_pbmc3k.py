import numpy as np
import pandas as pd
import scanpy as sc
from pathlib import Path
p = Path('input/pbmc3k/filtered_gene_bc_matrices/hg19')
a = sc.read_10x_mtx(p, var_names='gene_ids', make_unique=True, cache=False)
a.var['mt'] = a.var['gene_symbols'].str.upper().str.startswith('MT-')
sc.pp.calculate_qc_metrics(a, qc_vars=['mt'], percent_top=None, inplace=True)
cols=['n_genes_by_counts','total_counts','pct_counts_mt']
print('shape',a.shape,'mt genes',int(a.var.mt.sum()),'total counts',int(a.X.sum()),'sparsity',a.X.nnz/(a.n_obs*a.n_vars))
print(a.obs[cols].describe(percentiles=[.001,.01,.025,.05,.1,.25,.5,.75,.9,.95,.975,.99,.995,.999]).to_string())
print('quantile by n_genes decile:')
a.obs['gdec']=pd.qcut(a.obs.n_genes_by_counts,10,duplicates='drop')
print(a.obs.groupby('gdec',observed=True).agg(n=('pct_counts_mt','size'),mt_median=('pct_counts_mt','median'),mt_p95=('pct_counts_mt',lambda x:x.quantile(.95)),umis_median=('total_counts','median')).to_string())
for cut in [100,150,200,250,300,400,2500,3000,3500,4000]:
 print('genes',cut,'below',int((a.obs.n_genes_by_counts<cut).sum()),'above',int((a.obs.n_genes_by_counts>cut).sum()))
for cut in [5,8,10,12,15,20]:
 print('mt pct >',cut,int((a.obs.pct_counts_mt>cut).sum()))
for cut in [500,1000,2000,10000,15000,20000,25000]:
 print('umis',cut,'below',int((a.obs.total_counts<cut).sum()),'above',int((a.obs.total_counts>cut).sum()))
print('mt extreme',a.obs.nlargest(15,'pct_counts_mt')[cols].to_string())
print('high genes',a.obs.nlargest(15,'n_genes_by_counts')[cols].to_string())
print('genes detected >=3 cells:',int((np.asarray((a.X>0).sum(axis=0)).ravel()>=3).sum()))
