"""Local, reproducible analysis of the supplied MaxQuant proteinGroups table."""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-006-proteomics-end-to-end-real-world-qc/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006")))

import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import ttest_ind
from statsmodels.stats.multitest import multipletests

root=_PROTEOMICS_ROOT
out=_PROTEOMICS_OUTPUT
out.mkdir(parents=True, exist_ok=True)
d=pd.read_csv(_PROTEOMICS_INPUT,sep='\t',low_memory=False)
flags=['Reverse','Contaminant','Only identified by site']
flagged={c:d[c].fillna('').astype(str).str.strip().ne('') for c in flags}
clean=d.loc[~pd.concat(flagged,axis=1).any(axis=1)].copy()
used={'L':['L1','L2','H3'],'H':['L3','H1','H2']}
samples=used['L']+used['H']
columns=['LFQ intensity '+s for s in samples]
x=clean[columns].apply(pd.to_numeric,errors='coerce').mask(lambda a:a<=0)
log=np.log2(x)
headers=clean['Fasta headers'].fillna('')
human=headers.str.contains(r'OS=Homo sapiens(?:\s|$)|_HUMAN\b',regex=True,case=False)
anchor=log.loc[human & (log.notna().sum(axis=1)>=5)]
centered=anchor.sub(anchor.median(axis=1),axis=0)
offsets=centered.median(axis=0)
offsets=offsets-offsets.median()
normalized=log.sub(offsets,axis=1)
valid=(normalized[columns[:3]].notna().sum(axis=1)>=2)&(normalized[columns[3:]].notna().sum(axis=1)>=2)
z=normalized.loc[valid]
low=z[columns[:3]].to_numpy(dtype=float)
high=z[columns[3:]].to_numpy(dtype=float)
fc=np.nanmean(high,axis=1)-np.nanmean(low,axis=1)
with np.errstate(invalid='ignore',divide='ignore'):
 test=ttest_ind(high,low,axis=1,nan_policy='omit',equal_var=True)
p=np.asarray(test.pvalue,dtype=float)
# A constant measurement in all available samples provides no estimable variance.
nonfinite=~np.isfinite(p)
p[nonfinite]=1.0
adj=multipletests(p,alpha=.05,method='fdr_bh')[1]
result=pd.DataFrame({'protein_id':clean.loc[valid,'Protein IDs'].values,'log2fc':fc,'p_value':p,'adj_p_value':adj,'significant':adj<.05})
assert result.protein_id.is_unique and np.isfinite(result[['log2fc','p_value','adj_p_value']]).all().all()
assert ((result.p_value>=0)&(result.p_value<=1)&(result.adj_p_value>=0)&(result.adj_p_value<=1)).all()
result=result.sort_values(['adj_p_value','p_value','protein_id']).reset_index(drop=True)
result.to_csv(out/'de_results.csv',index=False)
manifest={
 'samples_used':used,
 'samples_excluded':['L4','H4'],
 'sample_qc_notes':{
  'L3':'Reassigned to H: E. coli/human LFQ sum ratio 1.958, matching H1/H2 (~1.9) rather than L1/L2/H3 (~0.6); raw intensity agrees.',
  'H3':'Reassigned to L: E. coli/human LFQ sum ratio 0.631, matching L1/L2 rather than H1/H2; raw intensity agrees.',
  'L4':'Excluded: identical to L1 in every row for LFQ, raw intensity, iBAQ, peptide and MS/MS-count columns (duplicate, not independent).',
  'H4':'Excluded: 2504/6507 cleaned proteins have positive LFQ versus 4958-5648 in other samples; human median protein-centered LFQ is ~4 log2 below others. Severe run-quality/quantification failure.'},
 'total_protein_groups':int(len(d)),
 'removed_reverse':int(flagged['Reverse'].sum()),
 'removed_contaminant':int(flagged['Contaminant'].sum()),
 'removed_only_identified_by_site':int(flagged['Only identified by site'].sum()),
 'protein_groups_after_cleaning':int(len(clean)),
 'proteins_tested':int(len(result)),
 'n_significant':int(result.significant.sum()),
 'fdr_threshold':0.05,
 'fold_change_cutoff':None,
 'intensity_columns_used':'LFQ intensity L1, L2, H3 (condition L); LFQ intensity L3, H1, H2 (condition H); MaxQuant LFQ intensity columns, positive values only',
 'filtering_rule':'Flagged decoy/reverse, contaminant or only-identified-by-site rows removed; zero LFQ treated as missing; >=2 positive measurements in each of the reassigned L and H conditions; no peptide-count cutoff.',
 'normalization_method':'Log2 LFQ followed by per-sample additive offsets: median over human-annotated proteins detected in >=5 of 6 used samples of (log2 LFQ minus within-protein across-sample median); offsets median-centered and subtracted. Human protein amount is invariant by design.',
 'imputation_method':'None; available-case means and t tests on proteins observed in >=2 samples of each condition.',
 'test_method':'Independent two-sided pooled-variance Student t-test on normalized log2 LFQ H vs L, with available replicates (2-3 each); Benjamini-Hochberg across all tested protein groups, significant if adjusted p < 0.05.',
 'processing_order':'Inspect flagged hits, species ratios, detection, run outliers and duplicate profiles; remove three types of flagged rows; reassign L3 to H and H3 to L using E. coli/human ratios; exclude duplicate L4 and failed H4; set nonpositive LFQ missing, log2-transform; human-anchor normalize; retain >=2 observed in each condition; H-L sample means and two-sided pooled t test; BH adjustment and significance call.'
}
(out/'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
sp=np.where(headers.str.contains('ECOLI|Escherichia coli',case=False,regex=True),'E. coli',np.where(human,'human','unclassified'))
sp_test=pd.Series(sp,index=clean.index).loc[valid].values
report=f'''Input: proteinGroups.txt; MaxQuant LFQ protein-group intensities. Python dependencies: pandas {pd.__version__}, numpy {np.__version__}.

QC: {len(d)} rows, flags reverse={flagged['Reverse'].sum()}, contaminant={flagged['Contaminant'].sum()}, site-only={flagged['Only identified by site'].sum()}; union removed {len(d)-len(clean)}, cleaned {len(clean)}. Sample positive-LFQ counts: '''+ ', '.join(f'{s}={int(clean["LFQ intensity "+s].gt(0).sum())}' for s in ['L1','L2','L3','L4','H1','H2','H3','H4'])+f'''.
L1/L4 identical in all checked abundance and peptide columns: duplicate excluded. H4 has severe quantification loss: excluded. E. coli/human abundance ratios in both LFQ and raw intensity separate L3 with H1/H2 and H3 with L1/L2; two samples reassigned (sample labels are not accepted blindly). Ratio diagnostics use protein annotations solely for QC, not to directly assign significance.

Measured log2 LFQ zero is undetected rather than zero abundance. Normalization uses the known invariant human component instead of global-proteome median, which could suppress real E. coli shifts. Human median-centered sample offsets in log2: '''+', '.join(f'{s}={offsets.iloc[i]:+.3f}' for i,s in enumerate(samples))+f'''. Anchor comprises {len(anchor)} human-annotated proteins quantified in >=5 samples. Test uses observed measurements only and >=2 in each condition, avoids optimistic left-censor imputation. Pooled-variance t test with two-sided alternative and BH FDR 0.05 across {len(result)} tested groups; {int(nonfinite.sum())} undefined test p values assigned 1 (conservative). No fold-change threshold.

Result: {int(result.significant.sum())} significant protein groups; among tested, E. coli {int((sp_test=='E. coli').sum())} with {int((result.set_index('protein_id').loc[clean.loc[valid,'Protein IDs'].values,'significant'].values & (sp_test=='E. coli')).sum())} significant, human {int((sp_test=='human').sum())}. Note: E. coli IDs may include ambiguous groups; a protein group is not necessarily a unique protein.

Human controls: {int((result.set_index('protein_id').loc[clean.loc[valid,'Protein IDs'].values,'significant'].values & (sp_test=='human')).sum())} tested human groups called significant despite invariant human protein; possible residual technical effects, test misspecification or false positives. Tested median log2(H/L): E. coli {float(np.median(fc[sp_test=='E. coli'])):.3f}, human {float(np.median(fc[sp_test=='human'])):.3f}. 

Limitations: sample reassignments inferred from reference-internal organism composition; confirm with core/facility if available. Biological versus technical replication cannot be determined from the export. Missingness is intensity-dependent; requiring bilateral detection omits condition-specific-only proteins. H4 is not rescued by normalization because its detection rate and LFQ distribution are abnormal. Equal variance and sample independence are assumptions with limited ability to check using only 2-3 measurements per group. Results are exploratory without independent validation. Source table unchanged.
'''
(out/'analysis_report.txt').write_text(report)
print('counts',len(d),len(clean),len(result),int(result.significant.sum()),'undefined',int(nonfinite.sum()))
print('offsets',offsets.to_dict())
print('species tested and significant',pd.crosstab(sp_test, result.set_index('protein_id').loc[clean.loc[valid,'Protein IDs'].values,'significant'].values).to_string())
print('top',result.head(8).to_string(index=False))
