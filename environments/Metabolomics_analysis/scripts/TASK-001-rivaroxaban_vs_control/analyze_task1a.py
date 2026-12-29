"""Local-only Task 1a analysis; reads ISA-Tab and MAF files next to this script."""
from pathlib import Path
import csv
import numpy as np
import pandas as pd
from scipy.stats import ttest_ind

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'results'
OUT.mkdir(exist_ok=True)
FIELDS = ['metabolite','database_identifier','formula','mz','log2_fold_change','p_value','fdr','vip','direction']
samples = pd.read_csv(ROOT/'s_MTBLS15531.txt',sep='\t',dtype=str,keep_default_na=False)
assert samples['Sample Name'].is_unique
sample_group = dict(zip(samples['Sample Name'],samples['Factor Value[Treatment]']))
all_results = []
counts = {}
for mode in ('negative','positive'):
    maf_path = ROOT/f'm_MTBLS15531_LC-MS_{mode}_reverse-phase_v2_maf.tsv'
    assay_path = ROOT/f'a_MTBLS15531_LC-MS_{mode}_reverse-phase.txt'
    assay = pd.read_csv(assay_path,sep='\t',dtype=str,keep_default_na=False)
    maf = pd.read_csv(maf_path,sep='\t',dtype=str,keep_default_na=False)
    assert assay['Sample Name'].is_unique and assay['MS Assay Name'].is_unique
    assert set(assay['Metabolite Assignment File']) == {maf_path.name}
    assert set(assay['Sample Name']) == set(sample_group)
    assert set(assay['Parameter Value[Scan polarity]']) == {mode}
    # ISA assay-name mapping is strict, including the 4 QC columns and all other groups.
    meta = list(maf.columns[:21])
    abundance = list(maf.columns[21:])
    assert 'metabolite_identification' in meta and len(abundance)==len(assay)
    assert len(set(abundance))==len(abundance)==len(set(assay['MS Assay Name']))
    mapping = assay.set_index('MS Assay Name')['Sample Name'].to_dict()
    assert set(abundance)==set(mapping)
    assert all(mapping[a] in sample_group for a in abundance)
    assert all(a==mapping[a] for a in abundance) # these files use assay name == sample name
    controls = [a for a in abundance if sample_group[mapping[a]]=='PBS control']
    treated = [a for a in abundance if sample_group[mapping[a]]=='rivaroxaban']
    assert len(controls)==len(treated)==4
    counts[mode] = (len(maf),len(abundance),len(controls),len(treated))
    log10 = maf[controls+treated].apply(pd.to_numeric,errors='coerce').to_numpy(dtype=float)
    assert np.isfinite(log10).all() and (log10>0).all(), 'Unexpected non-positive or missing MAF values: review imputation policy.'
    # Investigation data-transformation protocol: supplied peak intensities are already
    # sum-normalized and log10-transformed. Do not re-normalize or double-log them.
    # No missing/zeros in the selected columns; no imputation is necessary.
    # Welch's two-sided t test on log10 transformed normalized intensities.
    pvals = ttest_ind(log10[:,4:],log10[:,:4],axis=1,equal_var=False).pvalue
    assert np.isfinite(pvals).all()
    # Fold change means are on linear abundance scale, reconstructed from log10 MAF.
    # Log-sum-exp of base-10 intensities avoids numerical instability.
    from scipy.special import logsumexp
    fc = (logsumexp(log10[:,4:]*np.log(10),axis=1)-
          logsumexp(log10[:,:4]*np.log(10),axis=1))/np.log(2)
    # One orthogonal OPLS-DA component + one predictive component, fit per ion mode.
    # Pareto scale (center and divide each feature by sqrt(sample SD)).
    X = log10.T.copy()
    X -= X.mean(axis=0)
    sd = X.std(axis=0,ddof=1)
    valid = sd>1e-12
    X[:,valid] /= np.sqrt(sd[valid])
    X[:,~valid] = 0
    y = np.r_[-np.ones(4),np.ones(4)]
    w = X.T @ y
    w /= np.linalg.norm(w)
    t = X @ w
    p = X.T @ t / (t @ t)
    w_orth = p - w*(w@p)
    if np.linalg.norm(w_orth)>1e-12:
        w_orth /= np.linalg.norm(w_orth)
        t_orth = X @ w_orth
        p_orth = X.T @ t_orth/(t_orth@t_orth)
        X = X - np.outer(t_orth,p_orth)
    predictive_weights = X.T @ y
    predictive_weights /= np.linalg.norm(predictive_weights)
    # One predictive component: VIP_j = sqrt(number_of_features)*abs(weight_j).
    vip = np.sqrt(X.shape[1])*np.abs(predictive_weights)
    for i,row in maf.iterrows():
        all_results.append({'metabolite':row['metabolite_identification'],
             'database_identifier':row['database_identifier'], 'formula':row['chemical_formula'],
             'mz':row['mass_to_charge'], 'log2_fold_change':fc[i],
             'p_value':pvals[i], 'vip':vip[i],
             'direction':'up' if fc[i]>0 else 'down'})

result = pd.DataFrame(all_results)
assert len(result)==sum(v[0] for v in counts.values())
# BH across both modes (all features tested); identical annotation in different modes is
# a distinct feature and remains a distinct row, retaining each source MAF m/z.
p = result['p_value'].to_numpy()
order=np.argsort(p)
q=np.empty_like(p)
q[order]=np.minimum.accumulate((p[order]*len(p)/np.arange(1,len(p)+1))[::-1])[::-1].clip(0,1)
result['fdr']=q
result=result[FIELDS].sort_values(['p_value','metabolite','mz'],kind='stable').reset_index(drop=True)
sig=result[(result['vip']>1)&(result['p_value']<0.05)].copy()
result.to_csv(OUT/'all_metabolites.csv',index=False)
sig.to_csv(OUT/'differential_metabolites.csv',index=False)
up=(sig.direction=='up').sum(); down=(sig.direction=='down').sum()
lines=['# Task 1a — rivaroxaban versus PBS control','',
       'Samples: PBS control NC1–NC4 (n=4); rivaroxaban R01–R04 (n=4), in each ion mode. ',
       'ISA-Tab mapping: each MAF abundance header matches an assay `MS Assay Name`, which maps through assay `Sample Name` to sample-sheet `Factor Value[Treatment]`. Both modes have 24 mapped columns: NC1–NC4 (PBS), R01–R04 (rivaroxaban), RB1–RB4, ABX-R1–ABX-R4, ABX-RB1–ABX-RB4 (other treatments), QC01–QC04 (pooled QC). The latter 16 columns per mode were excluded from all statistics.','',
       f'Result: {len(result)} tested features (negative {counts["negative"][0]}, positive {counts["positive"][0]}); {len(sig)} significant by VIP > 1 and nominal p < 0.05 ({up} up, {down} down in rivaroxaban).', '',
       'Methods and assumptions: The investigation data-transformation protocol states prior 80% detection filtering, minimum-value imputation, sum normalization, QC-RSD filtering, then log10 transformation. We assume the supplied positive MAF values are those already-processed log10 intensities (absolute processing cannot be independently reconstructed without raw files). All selected values are finite and positive, so no further missing-value imputation, normalization or log transformation was applied. Two-sided Welch two-sample t-tests on log10 intensities; OPLS-DA fit independently by ion mode (one orthogonal and one predictive component) to centered, Pareto-scaled log10 intensities. Predictive VIP is sqrt(number of mode-specific features) × absolute normalized predictive weight; no threshold tuning or supervised feature preselection. Fold change is log2(mean rivaroxaban / mean PBS), with means on the back-transformed linear abundance scale (10^MAF value); FDR is BH across all tested rows, reported but not used for calling.', '',
       'Top 10 significant features by nominal p-value (annotations can recur across modes):','',
       '| Metabolite | m/z | log2 FC | p | VIP |','|---|---:|---:|---:|---:|']
for r in sig.head(10).itertuples(index=False):
    lines.append(f'| {str(r.metabolite).replace("|","/")} | {r.mz} | {r.log2_fold_change:.3f} | {r.p_value:.3g} | {r.vip:.3f} |')
lines += ['', 'Problems/limitations: Input files were placed directly in `task 1/`, not a `data/` subfolder; originals were not changed. No missing/nonpositive selected measurements were found. Annotated identities are putative per investigation protocol; the same name in two ion modes represents separate measured features. Four biological samples per group and supervised OPLS-DA make VIP and nominal calls exploratory, not proof of molecular identity or independent validation.']
(OUT/'report.md').write_text('\n'.join(lines)+'\n')
print(f'rows={len(result)}, significant={len(sig)}, up={up}, down={down}, per-mode={counts}')
print(sig.head(10).to_string(index=False))
