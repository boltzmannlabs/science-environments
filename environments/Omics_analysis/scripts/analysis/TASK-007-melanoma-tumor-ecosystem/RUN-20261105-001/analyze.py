import os
os.environ['OPENBLAS_NUM_THREADS']='4';os.environ['OMP_NUM_THREADS']='4';os.environ['MKL_NUM_THREADS']='4'
import numpy as np,pandas as pd,scanpy as sc, anndata as ad
from pathlib import Path
from scipy import sparse
P=Path(__file__).parent; OUT=P/'melanoma_tumor_ecosystem';OUT.mkdir(exist_ok=True)
source=P/'GSE72056_melanoma_single_cell_revised_v2.txt.gz'
# Exclude forbidden rows at CSV parsing: neither is loaded into memory or used downstream.
df=pd.read_csv(source,sep='\t',skiprows=[2,3],index_col=0,dtype='string',low_memory=False)
print('loaded',df.shape,'metadata',df.index[:5].tolist(),flush=True)
ids=df.columns.to_numpy(); tumors=df.iloc[0].astype(str).values
mat=df.iloc[1:]; genes=mat.index.to_numpy(); del df
X=mat.to_numpy(dtype=np.float32).T;del mat
print('matrix',X.shape,'min/max',np.nanmin(X),np.nanmax(X),'noninteger positive',np.mean((X>0)&(np.abs(X-np.round(X))>.0001)),flush=True)
pos=X[X>0];print('positive percentiles',np.percentile(pos,[1,25,50,75,90,99,99.9]),'nan',np.isnan(X).sum(),flush=True);del pos
# Log2(TPM+1) is suggested by data's fractional range, nonnegative zeros and upper bound.
# QC on gene detection and mitochondrial inferred TPM; no total-count normalization of pre-normalized data.
nd=(X>0).sum(axis=1);mt=np.char.startswith(genes.astype(str),'MT-');mtfrac=np.expm1(np.log(2)*X[:,mt]).sum(axis=1)/np.maximum(np.expm1(np.log(2)*X).sum(axis=1),1) if mt.any() else np.zeros(len(ids))
print('n_detect quantiles',np.percentile(nd,[0,1,5,25,50,75,95,99,100]),'mito fraction',np.percentile(mtfrac,[0,50,90,95,99,100]),'tumors',pd.Series(tumors).value_counts().to_dict(),flush=True)
valid=(nd>=500)&np.isfinite(X).all(axis=1)&(mtfrac<.3)
print('QC retained',sum(valid),'excluded detection',sum(nd<500),'excluded mito',sum(mtfrac>=.3),flush=True)
X=X[valid];ids=ids[valid];tumors=tumors[valid]
unique,counts=np.unique(genes,return_counts=True)
print('duplicate gene names',sum(counts>1),flush=True)
obj=ad.AnnData(X=X,obs=pd.DataFrame({'tumor_id':tumors},index=ids),var=pd.DataFrame(index=genes))
obj.var_names_make_unique();obj.var['mt']=np.char.startswith(np.asarray(obj.var_names,dtype=str),'MT-')
sc.pp.filter_genes(obj,min_cells=5)
print('postgene',obj.shape,'quantiles row_sum (log expression)',np.percentile(np.asarray(obj.X.sum(axis=1)).ravel(),[0,50,100]),flush=True)
obj.write_h5ad(OUT/'processed_log_expression.h5ad',compression='gzip')
# Select HVGs from original log expression, avoid housekeeping, mitochondria, RP, and immune receptors for broad structure.
sc.pp.highly_variable_genes(obj,n_top_genes=3000,flavor='seurat')
feature=obj.var['highly_variable'].to_numpy() & ~obj.var_names.str.startswith(('MT-','RPL','RPS','IGH','IGK','IGL','TRAV','TRBV','TRDV','TRGV'))
a=obj[:,feature].copy();sc.pp.scale(a,max_value=10);sc.tl.pca(a,n_comps=45,svd_solver='arpack',random_state=0)
sc.pp.neighbors(a,n_neighbors=20,n_pcs=35,random_state=0);sc.tl.umap(a,random_state=0)
for res in [.35,.65,1.0]:sc.tl.leiden(a,resolution=res,key_added=f'leiden_{res}',random_state=0,flavor='igraph',n_iterations=2)
obj.obsm['X_umap']=a.obsm['X_umap'];obj.obsm['X_pca']=a.obsm['X_pca'];obj.obsp['connectivities']=a.obsp['connectivities']
for res in [.35,.65,1.0]:obj.obs[f'leiden_{res}']=a.obs[f'leiden_{res}'].values
panels={'melanocyte':['SOX10','MITF','MLANA','PMEL','TYR','DCT','MIA','S100B','PRAME'], 'immune':['PTPRC','CD3D','CD3E','CD2','TRAC','CD79A','MS4A1','CD68','LYZ','NKG7'], 'stroma':['COL1A1','DCN','LUM','ACTA2','PECAM1','VWF','KDR'],'T':['CD3D','CD3E','TRAC','IL7R','CD8A'],'B':['CD79A','MS4A1','CD79B','CD74'],'myeloid':['LYZ','C1QA','C1QB','CD68','LST1'],'NK':['NKG7','GNLY','KLRD1','FCGR3A'],'fibroblast':['COL1A1','COL1A2','DCN','LUM'],'endothelial':['PECAM1','VWF','CLDN5','KDR'],'cycling':['MKI67','TOP2A','UBE2C','STMN1']}
for p,gs in panels.items():
    present=[x for x in gs if x in obj.var_names]
    obj.obs[p+'_score']=np.asarray(obj[:,present].X).mean(axis=1) if present else 0
sc.tl.rank_genes_groups(obj,groupby='leiden_0.65',method='wilcoxon',n_genes=25,pts=False,use_raw=False)
for c in obj.obs['leiden_0.65'].cat.categories:
    ss=obj.obs[obj.obs['leiden_0.65']==c];mk=sc.get.rank_genes_groups_df(obj,group=c)
    print('CLUSTER',c,'N',len(ss),'tumors',ss.tumor_id.value_counts().head(4).to_dict(),'scores',ss[[p+'_score' for p in panels]].mean().round(2).to_dict(),'genes',mk.names.head(14).tolist(),flush=True)
obj.write_h5ad(OUT/'clustering.h5ad',compression='gzip')
print('completed clustering',flush=True)
