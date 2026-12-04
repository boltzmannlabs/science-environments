import numpy as np
import scanpy as sc
import scrublet as scr
p = 'input/pbmc3k/filtered_gene_bc_matrices/hg19'
a = sc.read_10x_mtx(p, var_names='gene_ids', make_unique=True, cache=False)
a.var['mt'] = a.var['gene_symbols'].str.upper().str.startswith('MT-')
sc.pp.calculate_qc_metrics(a, qc_vars=['mt'], percent_top=None, inplace=True)
o=a.obs
qc=(o.n_genes_by_counts>=200)&(o.n_genes_by_counts<=2500)&(o.pct_counts_mt<=5)
print('qc pass',int(qc.sum()),'qc fail',int((~qc).sum()),flush=True)
b=a[qc].copy()
s=scr.Scrublet(b.X,expected_doublet_rate=0.06,sim_doublet_ratio=2.0,random_state=42)
scores, calls=s.scrub_doublets(n_prin_comps=30, use_approx_neighbors=False,verbose=True)
print('threshold',s.threshold_,'calls',sum(calls),'detected rate',s.detected_doublet_rate_,'detectable fraction',s.detectable_doublet_fraction_)
print('score quantiles',np.quantile(scores,[0,.01,.05,.25,.5,.75,.9,.95,.975,.99,.995,1]))
print('sim score quantiles',np.quantile(s.doublet_scores_sim_,[0,.01,.05,.25,.5,.75,.9,.95,.975,.99,.995,1]))
for t in [.15,.2,.25,.3,.35,.4,.5,.6]:
 print('score >=',t,int((scores>=t).sum()),'sim >=',t,int((s.doublet_scores_sim_>=t).sum()))
idx=np.argsort(scores)[-30:][::-1]
for i in idx:
 print(b.obs_names[i],round(float(scores[i]),4),bool(calls[i]),int(b.obs.n_genes_by_counts.iloc[i]),float(b.obs.pct_counts_mt.iloc[i]))
