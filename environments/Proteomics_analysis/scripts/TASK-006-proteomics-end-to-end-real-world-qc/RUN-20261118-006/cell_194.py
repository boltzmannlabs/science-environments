# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-006-proteomics-end-to-end-real-world-qc/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006")))

import pandas as pd, numpy as np, json, os
from scipy.stats import t as tdist

out_dir = str(_PROTEOMICS_OUTPUT)
os.makedirs(out_dir, exist_ok=True)
df = pd.read_parquet(str(_PROTEOMICS_WORKDIR / "cache" / "pg.parquet"))
samples = ['H1','H2','H3','H4','L1','L2','L3','L4']
X = df[samples].apply(pd.to_numeric, errors='coerce').to_numpy()
ids = df['Protein IDs'].to_numpy()
total = len(df)
rev = int((df['Reverse']=='+' ).sum()); cont=int((df['Contaminant']=='+').sum()); site=int((df['Only identified by site']=='+').sum())
kf = ~(((df['Reverse']=='+') ) | (df['Contaminant']=='+') | (df['Only identified by site']=='+')).to_numpy()
Xc = X[kf]; ids_c = ids[kf]; n_after = int(kf.sum())
mask = (Xc > 0).all(axis=1)
Xt = Xc[mask]; ids_t = ids_c[mask]
logX = np.log2(Xt)
meds = np.median(logX, axis=0); target = np.median(meds)
logX = logX - meds + target
cols = {s:i for i,s in enumerate(samples)}
A = logX[:, [cols[s] for s in ['L1','L2','L3','L4']]]
B = logX[:, [cols[s] for s in ['H1','H2','H3','H4']]]
mA=A.mean(1); mB=B.mean(1); vA=A.var(1,ddof=1); vB=B.var(1,ddof=1)
nA,nB = A.shape[1], B.shape[1]
se = np.sqrt(vA/nA + vB/nB); tstat=(mB-mA)/se
dof = (vA/nA+vB/nB)**2/((vA/nA)**2/(nA-1)+(vB/nB)**2/(nB-1))
pval = 2*tdist.sf(np.abs(tstat), dof)
log2fc = mB-mA
order=np.argsort(pval); rank=np.empty(len(pval)); rank[order]=np.arange(1,len(pval)+1)
adj_sorted=np.minimum.accumulate((pval[order]/(rank/len(pval)))[::-1])[::-1]; adj_sorted=np.clip(adj_sorted,0,1)
adj=np.empty_like(pval); adj[order]=adj_sorted
FDR=0.05
res=pd.DataFrame({'protein_id':ids_t,'log2fc':log2fc,'p_value':pval,'adj_p_value':adj,'significant':adj<=FDR})
res.to_csv(os.path.join(out_dir,'de_results.csv'), index=False)
manifest={
 'samples_used':{'L':['L1','L2','L3','L4'],'H':['H1','H2','H3','H4']},
 'samples_excluded':[],
 'sample_qc_notes':{},
 'total_protein_groups':int(total),'removed_reverse':rev,'removed_contaminant':cont,'removed_only_identified_by_site':site,
 'protein_groups_after_cleaning':n_after,'proteins_tested':int(len(res)),'n_significant':int(res['significant'].sum()),
 'fdr_threshold':FDR,'fold_change_cutoff':None,
 'intensity_columns_used':'LFQ intensity H1..H4, LFQ intensity L1..L4',
 'filtering_rule':'removed Reverse, Contaminant and Only-identified-by-site rows; then complete-case filter requiring positive LFQ intensity in all 8 samples',
 'normalization_method':'median normalization: per-sample median of log2 intensities centered to the overall median',
 'imputation_method':'none (complete-case filtering)',
 'test_method':'Welch two-sample t-test on per-protein sample means of log2 LFQ intensity, H minus L; Benjamini-Hochberg adjustment',
 'processing_order':'flag removal -> complete-case filter -> log2 -> median normalization -> Welch t-test -> BH correction'}
with open(os.path.join(out_dir,'run_manifest.json'),'w') as f: json.dump(manifest,f,indent=2)
print({k:v for k,v in manifest.items() if not isinstance(v,str)})
print(res.sort_values('adj_p_value').head(15).to_string(index=False))
print('n sig:',int(res['significant'].sum()))
