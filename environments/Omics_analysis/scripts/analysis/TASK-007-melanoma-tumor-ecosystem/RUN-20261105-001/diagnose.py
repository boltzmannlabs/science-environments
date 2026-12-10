import os
os.environ['OPENBLAS_NUM_THREADS']='4';os.environ['OMP_NUM_THREADS']='4'
import scanpy as sc,numpy as np,pandas as pd
from pathlib import Path
A=sc.read_h5ad(Path(__file__).parent/'melanoma_tumor_ecosystem'/'clustering.h5ad');x=A.X;obs=A.obs
print('genes mt',A.var_names[A.var_names.str.contains('MT-',regex=False)].tolist()[:10]);print('inverse row sums',np.percentile(np.expm1(x*np.log(2)).sum(1),[0,1,50,99,100]))
for tumor in obs.tumor_id.unique():
 s=obs[obs.tumor_id==tumor];print('TUMOR',tumor,len(s),'clusters',s['leiden_0.65'].value_counts().head(6).to_dict(),'median markers',s[['melanocyte_score','immune_score','T_score','B_score','myeloid_score','fibroblast_score']].median().round(2).to_dict())
for c in ['3','4','14','17','20','21','22']:
 s=obs[obs['leiden_0.65']==c];print('CLUSTER',c,'tumor stats',s.groupby('tumor_id')[['melanocyte_score','immune_score','T_score','B_score','myeloid_score','fibroblast_score','endothelial_score']].agg(['mean','count']).round(2).to_string())
for genes in [['PTPRC','SOX10','MITF','MLANA','MIA','PMEL','TYR','DCT','AXL','NGFR','PRAME','CD3D','CD79A','COL1A1','PECAM1']]:
 for c in ['3','4','14','17']:
  s=A[A.obs['leiden_0.65']==c, [g for g in genes if g in A.var_names]]
  print('gene expression',c,dict(zip(s.var_names,np.round(s.X.mean(axis=0),2))))
