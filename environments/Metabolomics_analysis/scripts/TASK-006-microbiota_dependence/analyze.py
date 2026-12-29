import pandas as pd, numpy as np
from scipy import stats
import math
import os

BASE = os.environ.get("METAB_WORKDIR", "meta_5")
IN = BASE + '/inputs'
OUT = BASE + '/outputs'
RES = BASE + '/results'

EXPERIMENTAL = {
    'NC':   ['NC1','NC2','NC3','NC4'],
    'R':    ['R01','R02','R03','R04'],
    'RB':   ['RB1','RB2','RB3','RB4'],
    'ABX-R': ['ABX-R1','ABX-R2','ABX-R3','ABX-R4'],
    'ABX-RB': ['ABX-RB1','ABX-RB2','ABX-RB3','ABX-RB4'],
}
QC = ['QC01','QC02','QC03','QC04']
COMPARISONS = {
    'A': ('RB','R'),      # RB vs R
    'B': ('ABX-RB','ABX-R'),  # ABX-RB vs ABX-R
}

def load_maf(path, mode):
    df = pd.read_csv(path, sep='\t')
    cols = ['database_identifier','metabolite_identification'] + list(EXPERIMENTAL.values())[0] + list(EXPERIMENTAL.values())[1] + list(EXPERIMENTAL.values())[2] + list(EXPERIMENTAL.values())[3] + list(EXPERIMENTAL.values())[4]
    # keep QC columns too but only need experimental
    meta = df[['database_identifier','metabolite_identification']].copy()
    vals = df[[s for g in EXPERIMENTAL.values() for s in g]].copy()
    vals = vals.astype(float)
    meta['ion_mode'] = mode
    return meta, vals

def opls_vip(X, y):
    """Single-component OPLS-DA (Wold/Eriksson form) VIP.
    X: n x p scaled/centered already. y: n x 1 centered.
    Returns vip (length p)."""
    n, p = X.shape
    w = X.T @ y
    wn = np.linalg.norm(w)
    if wn == 0:
        return np.zeros(p)
    w = w / wn
    t = X @ w  # scores
    # VIP formula (single component, Eriksson/Wold):
    # VIP_j = sqrt( p * (sum_i x_ij * t_i * w_j)^2 / sum_i (x_ij * t_i)^2 )
    xt = X * t[:, None]                        # n x p
    S = xt.sum(axis=0)                         # sum_i x_ij t_i
    denom = (xt**2).sum(axis=0)                # sum_i (x_ij t_i)^2
    denom = np.where(denom == 0, 1e-30, denom)
    vip = np.sqrt( p * (w * S)**2 / denom )
    vip = np.where(S == 0, 0.0, vip)
    return vip

def analyze(mode, path):
    df = pd.read_csv(path, sep='\t')
    meta = df[['database_identifier','metabolite_identification']].copy()
    meta['ion_mode'] = mode
    exp_cols = [s for g in EXPERIMENTAL.values() for s in g]
    vals = df[exp_cols].astype(float)
    # drop features with any missing
    mask = vals.notna().all(axis=1)
    meta = meta[mask].reset_index(drop=True)
    vals = vals[mask].reset_index(drop=True)
    results = []
    for cname, (g_treat, g_ctrl) in COMPARISONS.items():
        t_samples = EXPERIMENTAL[g_treat]
        c_samples = EXPERIMENTAL[g_ctrl]
        sub = vals[t_samples + c_samples]   # p_features x n_samples
        n_samples = sub.shape[1]  # number of samples = columns of sub
        # (t_samples + c_samples) column order preserved
        y = np.array([1.0 if j < len(t_samples) else 0.0 for j in range(n_samples)], dtype=float)
        yc = y - y.mean()  # centered per sample
        # center/scale per feature (row) across samples
        means = sub.mean(axis=1, numeric_only=True).values.reshape(-1,1)   # p x 1
        sd = sub.std(axis=1, ddof=1, numeric_only=True).values.reshape(-1,1)
        sd = np.where(sd == 0, 1.0, sd)
        X = (sub.values - means) / sd              # p x n
        Xfull = X.T                                # n x p
        vip = opls_vip(Xfull, yc)                  # length p
        # t-test Welch
        from scipy.stats import ttest_ind
        rows = []
        for feat_idx in range(sub.shape[0]):
            xv = sub.iloc[feat_idx]
            tv = xv[t_samples].values.astype(float)
            cv = xv[c_samples].values.astype(float)
            mean_t = np.mean(tv); mean_c = np.mean(cv)
            log10_fc = mean_t - mean_c
            log2_fc = log10_fc * math.log2(10)
            direction = 'up' if log10_fc > 0 else ('down' if log10_fc < 0 else 'flat')
            try:
                tstat, pval = ttest_ind(tv, cv, equal_var=False)
            except Exception:
                tstat, pval = np.nan, np.nan
            vip_val = vip[feat_idx] if feat_idx < len(vip) else np.nan
            rows.append({
                'ion_mode': mode,
                'database_identifier': meta.loc[feat_idx, 'database_identifier'],
                'metabolite_identification': meta.loc[feat_idx, 'metabolite_identification'],
                'comparison': cname,
                'log2_fold_change': log2_fc,
                'direction': direction,
                'mean_treatment': mean_t,
                'mean_control': mean_c,
                'p_value': pval,
                'vip': vip_val,
            })
        res = pd.DataFrame(rows)
        results.append(res)
    return pd.concat(results, ignore_index=True)

all_res = []
neg = analyze('negative', IN + '/m_MTBLS15531_LC-MS_negative_reverse-phase_v2_maf.tsv')
pos = analyze('positive', IN + '/m_MTBLS15531_LC-MS_positive_reverse-phase_v2_maf.tsv')
all_res = pd.concat([neg, pos], ignore_index=True)
all_res.to_csv(RES + '/all_results.tsv', sep='\t', index=False)
print('total rows:', len(all_res))
print('per comparison x mode:')
print(all_res.groupby(['comparison','ion_mode']).size())
print()
print('A significant (VIP>1 & p<0.05):')
A = all_res[(all_res.comparison=='A')]
print('total A rows:', len(A), 'significant:', ((A.vip>1) & (A.p_value<0.05)).sum())
print(A[(A.vip>1) & (A.p_value<0.05)].groupby('ion_mode').size())
print()
print('B significant:')
B = all_res[(all_res.comparison=='B')]
print('total B rows:', len(B), 'significant:', ((B.vip>1) & (B.p_value<0.05)).sum())
print(B[(B.vip>1) & (B.p_value<0.05)].groupby('ion_mode').size())
