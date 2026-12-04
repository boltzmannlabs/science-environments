import gzip
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import sparse
import anndata as ad

root=Path(__file__).resolve().parent
with gzip.open(root/'GSE72857_experimental_design.txt.gz','rt') as f:
    design=pd.read_csv(f,sep='\t',skiprows=19,dtype=str)
design=design.set_index('Well_ID',verify_integrity=True)
with gzip.open(root/'GSE72857_umitab.txt.gz','rt') as f:
    table=pd.read_csv(f,sep='\t',index_col=0,dtype={cell:np.int32 for cell in design.index})
print('matrix gene x cell',table.shape,flush=True)
assert table.columns.is_unique and table.index.is_unique
print('alignment:',list(table.columns[:5]),list(design.index[:5]),list(table.columns[-5:]),list(design.index[-5:]),'missing',len(set(design.index)-set(table.columns)),'extra',len(set(table.columns)-set(design.index)),flush=True)
assert set(table.columns)==set(design.index)
assert (table.values>=0).all()
x=sparse.csr_matrix(table.to_numpy().T.copy())
a=ad.AnnData(x,obs=design.loc[table.columns].copy(),var=pd.DataFrame(index=table.index.copy()))
del table,x
print('sparse nnz',a.X.nnz,flush=True)
a.obs['n_counts']=np.asarray(a.X.sum(axis=1)).ravel()
a.obs['n_genes']=np.diff(a.X.indptr)
mt=a.var_names.str.lower().str.startswith('mt-')
a.obs['pct_mt']=np.asarray(a.X[:,mt].sum(axis=1)).ravel()/a.obs['n_counts'].clip(lower=1)*100
print('mitochondrial genes',list(a.var_names[mt]))
for k,g in a.obs.groupby('Batch_desc'):
    print(k,'n',len(g),'counts [0,10,50,90,100]',np.quantile(g.n_counts,[0,.1,.5,.9,1]).astype(int),'genes',np.quantile(g.n_genes,[0,.1,.5,.9,1]).astype(int),'mt median',round(g.pct_mt.median(),2),'zero-well',sum(g.Number_of_cells=='0'),flush=True)
a.obs[['Batch_desc','Seq_batch_ID','Amp_batch_ID','Mouse_ID','Plate_ID','Number_of_cells','n_counts','n_genes','pct_mt']].to_csv(root/'qc_all_cells.csv',index_label='cell_id')
# Keep the original, genetically unperturbed sorted and unsorted myeloid populations.
focus=['Unsorted myeloid','CMP CD41','CMP Flt3+ Csf1r+','CMP Irf8-GFP+ MHCII+']
a=a[a.obs.Batch_desc.isin(focus)].copy()
print('focus cells',a.n_obs)
for f,g in a.obs.groupby('Batch_desc'):
 print('FOCUS',f,len(g),'genes percentiles',np.quantile(g.n_genes,[0,.05,.1,.25,.5,.75,.9,.95,1]),'counts',np.quantile(g.n_counts,[0,.05,.1,.5,.9,.95,1]),flush=True)
a.write_h5ad(root/'focus_unfiltered.h5ad',compression='gzip')
