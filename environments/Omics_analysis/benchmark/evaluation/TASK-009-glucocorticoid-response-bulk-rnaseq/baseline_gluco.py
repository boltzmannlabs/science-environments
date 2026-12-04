"""Plain paired t-test baseline on the paper file's per-sample LN(RPKM) values. Writes mono/macro DE csvs in the run format."""
import sys, numpy as np, pandas as pd
from scipy import stats
d=pd.read_csv(sys.argv[1]); out=sys.argv[2]
cols=[c for c in d.columns if c.startswith("mu_")]
# order: mono DMSO a-d, mono TA a-d, mac DMSO a-d, mac TA a-d
X=d[cols].values; assert X.shape[1]==16
blocks={"mono":(X[:,0:4],X[:,4:8]),"macro":(X[:,8:12],X[:,12:16])}
pc={"mono":"Mo-DMSO_vs_TA_padj","macro":"Mf-DMSO_vs_TA_padj"}
for ct,(v,t) in blocks.items():
    diff=(t-v); m=diff.mean(1); sd=diff.std(1,ddof=1); tt=m/(sd/2+1e-12); p=2*stats.t.sf(abs(tt),3)
    keep=d[pc[ct]].notna().values
    q=np.full(len(p),np.nan); from statsmodels.stats.multitest import multipletests
    q[keep]=multipletests(p[keep],method="fdr_bh")[1]
    lfc=m/np.log(2)
    o=pd.DataFrame({"gene_id":d.feature_id,"log2_fold_change":lfc,"p_value":p,"adj_p_value":q})[keep]
    o["significant"]=(o.adj_p_value<0.05)&(o.log2_fold_change.abs()>=1)
    o.to_csv(f"{out}/baseline_{ct}.csv",index=False); print(ct,len(o),o.significant.sum())
