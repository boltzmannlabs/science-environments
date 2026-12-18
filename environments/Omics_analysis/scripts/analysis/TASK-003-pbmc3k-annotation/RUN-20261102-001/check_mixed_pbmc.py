import scanpy as sc
import numpy as np
from scipy import sparse
import os
p=os.environ.get('OMICS_INPUT_FILE', 'inputs/clustered.h5ad')
a=sc.read_h5ad(p)
genes='CD3D CD3E TRAC CD4 CD8A CD8B IL7R CCR7 LTB TCF7 LEF1 MAL SELL GZMK CCL5 NKG7 GNLY GZMB XCL1 XCL2 KLRC1 KLRD1 FCGR3A CD14 CD1C CLEC10A CLEC4C FCER1A LYZ FCN1 S100A8 MS4A1 CD79A CD79B PPBP PF4 GP9'.split()
idx={g:a.var_names.get_loc(g) for g in genes if g in a.var_names}
for c in sorted(a.obs.cluster_id.unique(),key=int):
 rows=np.flatnonzero(a.obs.cluster_id.to_numpy()==c)
 x=a.layers['counts'][rows,:].tocsr() if sparse.issparse(a.layers['counts']) else a.layers['counts'][rows,:]
 print('\nCLUSTER',c,'n',len(rows),'median_counts',float(np.median(np.asarray(x.sum(axis=1)).ravel())),'median_genes',float(np.median(np.asarray((x>0).sum(axis=1)).ravel())))
 g=['CD3D','CD3E','TRAC','CD4','CD8A','CD8B','IL7R','CCR7','TCF7','LEF1','GZMK','CCL5','NKG7','GNLY','GZMB','XCL1','XCL2','KLRC1','KLRD1','FCGR3A','CD14','CD1C','CLEC10A','CLEC4C','FCER1A','MS4A1','CD79A','PPBP']
 print(' '.join(f'{name}:{np.mean(x[:,idx[name]].toarray()>0):.0%}' for name in g if name in idx))
 def b(name): return np.asarray(x[:,idx[name]].toarray()).ravel()>0
 print('co-detect CD3D&NKG7',np.mean(b('CD3D')&b('NKG7')),'CD3D&XCL1',np.mean(b('CD3D')&b('XCL1')),'FCER1A&CD1C',np.mean(b('FCER1A')&b('CD1C')))
