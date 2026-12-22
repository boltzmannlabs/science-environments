import os
os.environ['OPENBLAS_NUM_THREADS']='2';os.environ['OMP_NUM_THREADS']='2'
import scanpy as sc,numpy as np,pandas as pd
from sklearn.neighbors import NearestNeighbors
root=os.environ.get('OMICS_OUTPUT_DIR', 'outputs')
input_file=os.environ.get('OMICS_INPUT_FILE', 'inputs/DLPFC_151673_agent_input.h5ad')
a=sc.read_h5ad(input_file)
coords=np.asarray(a.obsm['spatial'],float)
for candidate in ['expr_0p7_lam1','expr_1p0_lam1']:
 lab=pd.read_csv(root+'/'+candidate+'.csv',dtype={'spot_id':str}); assert lab.spot_id.tolist()==a.obs_names.tolist()
 a.obs['domain_id']=lab.domain_id.astype(str).to_numpy(); sc.pp.filter_genes(a,min_cells=10)
 sc.pp.normalize_total(a,target_sum=1e4);sc.pp.log1p(a)
 sc.tl.rank_genes_groups(a,'domain_id',method='wilcoxon',corr_method='benjamini-hochberg',tie_correct=True,n_genes=a.n_vars)
 print('\nCANDIDATE',candidate,flush=True)
 nn=NearestNeighbors(n_neighbors=7).fit(coords).kneighbors(coords,return_distance=False)[:,1:]; labs=lab.domain_id.to_numpy()
 for d in sorted(np.unique(labs)):
  mask=labs==d;df=sc.get.rank_genes_groups_df(a,group=str(d));df=df[(df.pvals_adj<.01)&(df.scores>0)]
  print('domain',d,'size',int(sum(mask)),'median xy',np.median(coords[mask],axis=0).astype(int).tolist(),'xy range',np.quantile(coords[mask],[.1,.9],axis=0).astype(int).tolist(),'agreement',round(float(np.mean(labs[nn[mask]]==d)),3),'top markers',df.names.iloc[:18].tolist(),flush=True)
 a=sc.read_h5ad(input_file)
