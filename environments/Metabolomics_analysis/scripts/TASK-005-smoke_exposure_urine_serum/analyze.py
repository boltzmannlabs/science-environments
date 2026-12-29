import pandas as pd, numpy as np
from scipy import stats

def BH(p):
    p = np.array(p, dtype=float)
    n = len(p)
    order = np.argsort(p)
    p_sorted = p[order]
    adjusted = np.minimum(1.0, np.array([np.min(p_sorted[i:] * n / np.arange(i+1, n+1)) for i in range(n)]))
    q = np.empty(n); q[order] = adjusted
    return q

def analyze(acc, biofluid):
    rows_all = []
    for pol in ['negative','positive']:
        df = pd.read_csv(f'data/{acc}.m_{acc}_LC-MS_{pol}_reverse-phase_v2_maf.tsv', sep='\t')
        names = df['metabolite_identification'].astype(str).str.strip()
        mask = names != 'nan'
        df = df[mask].reset_index(drop=True)
        names = names[mask].values
        s9 = [c for c in df.columns if '_9w_' in c]
        ctrl = [c for c in s9 if '_n_' in c]
        smoke = [c for c in s9 if '_p_' in c]
        vals = df[s9].values.astype(float)
        col_names = s9
        # per-sample median normalization (median of positive intensities)
        per_sample_med = np.nanmedian(np.where(vals<=0, np.nan, vals), axis=0)
        per_sample_med = np.where(np.isnan(per_sample_med), 1.0, per_sample_med)
        norm = vals / per_sample_med
        # pseudo-count: half of min positive intensity (after normalization)
        pos = norm[norm>0]
        pc = 0.5 * pos.min()
        logv = np.log2(np.where(norm>0, norm, pc))
        for i in range(len(df)):
            nm = names[i]
            ci = [col_names.index(c) for c in ctrl]
            si = [col_names.index(c) for c in smoke]
            ctrl_v = logv[i, ci]; smoke_v = logv[i, si]
            if np.isnan(ctrl_v).sum() > 3 or np.isnan(smoke_v).sum() > 3:
                continue
            if np.nanstd(ctrl_v) == 0 and np.nanstd(smoke_v) == 0:
                continue
            lf = np.nanmedian(smoke_v) - np.nanmedian(ctrl_v)
            try:
                t, p = stats.ttest_ind(smoke_v, ctrl_v, equal_var=False, nan_policy='omit')
            except Exception:
                p = np.nan
            rows_all.append({'metabolite': nm, 'database_identifier': '', 'chemical_formula': '',
                             'mz': df['mass_to_charge'].iloc[i], 'polarity': pol, 'biofluid': biofluid,
                             'log2_fold_change': lf, 'p_value': p,
                             'direction': 'up' if lf > 0 else ('down' if lf < 0 else 'ns')})
    pvals = np.array([r['p_value'] for r in rows_all], dtype=float)
    q = BH(pvals)
    for j, r in enumerate(rows_all):
        r['fdr'] = q[j]
    out = pd.DataFrame(rows_all).dropna(subset=['p_value']).reset_index(drop=True)
    out = out.sort_values('fdr').reset_index(drop=True)
    out['significant'] = out['fdr'] < 0.05
    return out

urine = analyze('MTBLS15779', 'urine')
serum = analyze('MTBLS15773', 'serum')
urine.to_csv('results/urine_all_metabolites.csv', index=False)
serum.to_csv('results/serum_all_metabolites.csv', index=False)
print('urine sig:', urine['significant'].sum(), 'of', len(urine))
print('serum sig:', serum['significant'].sum(), 'of', len(serum))
print(urine[['metabolite','mz','log2_fold_change','p_value','fdr','direction']].head(12).to_string())
print(serum[serum['significant']][['metabolite','mz','log2_fold_change','p_value','fdr','direction']].to_string())
