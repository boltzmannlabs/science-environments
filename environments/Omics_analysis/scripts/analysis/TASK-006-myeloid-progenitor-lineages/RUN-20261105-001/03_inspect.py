from pathlib import Path
import numpy as np,pandas as pd,scanpy as sc
from scipy import sparse
p=Path(__file__).resolve().parent
a=sc.read_h5ad(p/'clustered.h5ad'); c='leiden_0.55'
print('QC',a.obs.groupby(c,observed=True)[['n_genes','n_counts','pct_mt']].median().round(2).to_string())
print('PLATES\n',pd.crosstab(a.obs[c],a.obs.Plate_ID).to_string())
for k in a.obs[c].cat.categories:
 t=sc.get.rank_genes_groups_df(a,group=k)
 print('CLUSTER',k,'top (exclude ribosomal)',[(r.names,round(r.logfoldchanges,1),round(r.pvals_adj,4)) for r in t.itertuples() if not r.names.startswith(('Rpl','Rps','Hist','Gm'))][:35])
markers=['Kit','Cd34','Flt3','Csf1r','Irf8','Spi1','Cebpa','Cebpe','Gata1','Gata2','Klf1','Car1','Car2','Hbb-b1','Hba-a1','Itga2b;GPalpha IIb','Pf4','Gp9','Mpl','Mpo','Elane','Prtn3','Ctsg','Fcgr3','S100a8','S100a9','Lyz2','Csf3r','Ms4a3','Ly6c2','Ly6c1','Ccr2','Ccr7','Cd74','H2-Aa','H2-Ab1','Cst3','Itgax','Xcr1','Clec9a','Siglech','Bst2','Ly6d','Gzmb','Id2','Nkg7','Ccl5','Cd3e','Cd19','Mki67','Top2a','Pclaf']
markers=[m for m in markers if m in a.var_names]
print('known markers',markers)
for k in a.obs[c].cat.categories:
 sub=a[a.obs[c]==k,markers].X.toarray(); vals=np.asarray(sub.mean(0)).ravel(); freq=(sub>0).mean(0)
 print('SIGNATURE',k,' '.join(f'{m}:{v:.2f}/{f:.0%}' for m,v,f in zip(markers,vals,freq) if f>.08),flush=True)
sc.tl.paga(a,groups=c)
connect=a.uns['paga']['connectivities'].toarray()
print('PAGA matrix',np.round(connect,2))
print('EDGES',[(i,j,round(connect[i,j],2)) for i in range(len(connect)) for j in range(i+1,len(connect)) if connect[i,j]>.04])
