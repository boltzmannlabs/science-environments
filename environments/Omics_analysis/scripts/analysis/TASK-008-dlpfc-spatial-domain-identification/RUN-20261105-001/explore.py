import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import scanpy as sc, numpy as np, pandas as pd, scipy.sparse as sp
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics import silhouette_score
import igraph as ig, leidenalg as la
A=os.environ.get('OMICS_INPUT_FILE', 'inputs/DLPFC_151673_agent_input.h5ad')
ROOT=os.environ.get('OMICS_OUTPUT_DIR', 'outputs')
os.makedirs(ROOT, exist_ok=True)
a=sc.read_h5ad(A); coords=np.asarray(a.obsm['spatial'],float); n=a.n_obs
raw=a.X.copy()
mt=np.asarray(a.var_names.str.startswith('MT-')); totals=np.asarray(raw.sum(1)).ravel(); ng=np.asarray((raw>0).sum(1)).ravel(); mtfrac=np.asarray(raw[:,mt].sum(1)).ravel()/totals
print('qc total,genes,mito',[(v,np.quantile(v,[0,.01,.1,.5,.9,.99,1]).round(2).tolist()) for v in (totals,ng,mtfrac)],flush=True)
print('mt high >0.2',int(sum(mtfrac>.2)), 'integer',bool(np.allclose(raw.data,np.rint(raw.data))))
sc.pp.filter_genes(a,min_cells=10)
a=a[:,~np.asarray(a.var_names.str.startswith('MT-'))].copy()
sc.pp.normalize_total(a,target_sum=1e4);sc.pp.log1p(a)
sc.pp.highly_variable_genes(a,n_top_genes=3000,flavor='seurat')
b=a[:,a.var.highly_variable].copy()
sc.pp.scale(b,max_value=10);sc.tl.pca(b,n_comps=30,svd_solver='arpack',random_state=17)
pc=np.asarray(b.obsm['X_pca'][:,:25]); pc=pc/(np.std(pc,axis=0)**.35)
kn=NearestNeighbors(n_neighbors=13).fit(coords); ds,ix=kn.kneighbors(coords);pitch=np.median(ds[:,1]); print('pitch',pitch,'spatial_dists',np.quantile(ds[:,1:9],[.05,.5,.95],axis=0),flush=True)
sidx=ix[:,1:9]; sd=ds[:,1:9]
S=sp.csr_matrix((np.ones(n*8),(np.repeat(np.arange(n),8),sidx.ravel())),shape=(n,n)); S=S.maximum(S.T); S=S.multiply(S.sum(axis=1).power(-1)) if False else S
sm=S.multiply(1/np.asarray(S.sum(axis=1)).ravel()[:,None]); smooth=.6*pc+.4*(sm@pc)
# Shared local + short-distance expression neighbors. Drop extreme distances (no tissue jumps).
exds,exidx=NearestNeighbors(n_neighbors=18).fit(smooth).kneighbors(smooth)
r=np.repeat(np.arange(n),8); c=sidx.ravel();
fd=np.sqrt(np.sum((smooth[r]-smooth[c])**2,axis=1)); sig=np.median(fd)
print('expression local median distance',sig,flush=True)
sw=np.exp(-.5*(fd/sig)**2)*np.exp(-.5*(sd.ravel()/(2*pitch))**2)
W=sp.coo_matrix((sw,(r,c)),shape=(n,n)).tocsr(); W=W.maximum(W.T)
r2=np.repeat(np.arange(n),17);c2=exidx[:,1:].ravel();dd=np.sqrt(np.sum((coords[r2]-coords[c2])**2,axis=1)); feat=exds[:,1:].ravel(); keep=dd<3*pitch
E=sp.coo_matrix((.38*np.exp(-.5*(feat[keep]/sig)**2)*np.exp(-.5*(dd[keep]/(2*pitch))**2),(r2[keep],c2[keep])),shape=(n,n)).tocsr();W=(W+E.maximum(E.T)).tocsr();W.setdiag(0);W.eliminate_zeros()
upper=sp.triu(W,k=1).tocoo();g=ig.Graph(n=n,edges=list(zip(upper.row.tolist(),upper.col.tolist())),directed=False);g.es['weight']=upper.data.tolist()
print('graph',g.vcount(),g.ecount(),'components',len(g.components()),flush=True)
for res in [.2,.35,.5,.7,.9,1.2,1.6]:
 p=la.find_partition(g,la.RBConfigurationVertexPartition,weights='weight',resolution_parameter=res,seed=17)
 label=np.asarray(p.membership); counts=np.bincount(label)
 local=np.mean(label[r]==label[c]); sil=silhouette_score(smooth,label,sample_size=min(2500,n),random_state=17) if len(counts)>1 else -1
 print('res',res,'n',len(counts),'sizes',sorted(counts.tolist()),'spatial agreement',round(local,3),'silhouette',round(sil,3),flush=True)
 pd.DataFrame({'spot_id':a.obs_names,'domain_id':label}).to_csv(f'{ROOT}/exploration_{str(res).replace(".","p")}.csv',index=False)
# Molecular communities on smoothed expression, then short-range spatial denoising.
sc.pp.neighbors(b,n_neighbors=20,n_pcs=25,random_state=17)
for res in [.3,.5,.7,1.0]:
 sc.tl.leiden(b,resolution=res,random_state=17,key_added='expr')
 labs=b.obs['expr'].cat.codes.to_numpy();k=len(np.unique(labs))
 centers=np.array([smooth[labs==j].mean(axis=0) for j in range(k)])
 # Class-specific empirical scales; expression loss compared with local smoothing votes.
 dist=np.sum((smooth[:,None,:]-centers[None,:,:])**2,axis=2)
 scale=np.median(np.min(dist,axis=1)); dist=dist/scale
 for lam in [0,1,2,3]:
  labels=labs.copy()
  for step in range(12):
   neighbor=np.array([np.sum(sidx==0,axis=1)]) if False else np.column_stack([(labels[sidx]==j).sum(axis=1) for j in range(k)])
   change=np.argmin(dist+lam*(8-neighbor)/8,axis=1)
   if np.array_equal(change,labels): break
   labels=change
  counts=np.bincount(labels,minlength=k)
  sil=silhouette_score(smooth,labels,sample_size=2000,random_state=17) if np.all(counts) else float('nan')
  print('expr',res,'lambda',lam,'groups',k,'counts',sorted(counts.tolist()),'agreement',round(float(np.mean(labels[r]==labels[c])),3),'sil',round(sil,3),flush=True)
  pd.DataFrame({'spot_id':a.obs_names,'domain_id':labels}).to_csv(f'{ROOT}/expr_{str(res).replace(".","p")}_lam{lam}.csv',index=False)
