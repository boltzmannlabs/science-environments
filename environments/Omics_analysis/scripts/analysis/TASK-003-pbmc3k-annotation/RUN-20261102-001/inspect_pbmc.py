import scanpy as sc
import numpy as np
import pandas as pd
from scipy import sparse
import os
p=os.environ.get('OMICS_INPUT_FILE', 'inputs/clustered.h5ad')
a=sc.read_h5ad(p)
print('SHAPE',a.shape,'unique cell IDs',a.obs_names.is_unique,'unique genes',a.var_names.is_unique)
print('OBS',list(a.obs.columns),'VAR',list(a.var.columns),'LAYERS',list(a.layers),'OBSM',[(k,v.shape) for k,v in a.obsm.items()],'RAW',None if a.raw is None else a.raw.shape)
print('CLUSTERS',a.obs['cluster_id'].value_counts(dropna=False).to_string())
print('GENE EXAMPLES',list(a.var_names[:35]))
print('X',type(a.X).__name__,'COUNT',type(a.layers['counts']).__name__)
for name,x in [('X',a.X),('counts',a.layers['counts'])]:
 d=x.data if sparse.issparse(x) else np.asarray(x).ravel()
 print(name,'min',np.min(d),'max',np.max(d),'nonzero',np.count_nonzero(d),'nan',np.isnan(d).sum(),'first nonzero',d[:15])
print('obs head',a.obs.head().to_string())
print('var head',a.var.head().to_string())
