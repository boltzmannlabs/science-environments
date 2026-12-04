"""Reproducible LFQ differential-abundance analysis of the supplied MaxQuant table."""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-005-proteomics-end-to-end-mixed-proteome/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005")))

from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy import optimize, special, stats
from statsmodels.stats.multitest import multipletests

ROOT = _PROTEOMICS_ROOT
SOURCE = _PROTEOMICS_INPUT
OUT = _PROTEOMICS_OUTPUT
OUT.mkdir(parents=True, exist_ok=True)
FDR = 0.05
MIN_ABS_LOG2FC = 1.0
samples = ('H1', 'H2', 'H3', 'L1', 'L2', 'L3')
cols = [f'LFQ intensity {sample}' for sample in samples]
flags = ('Reverse', 'Contaminant', 'Only identified by site')
d = pd.read_csv(SOURCE, sep='\t', low_memory=False, dtype={'Protein IDs':str})
assert d['Protein IDs'].notna().all() and d['Protein IDs'].is_unique
counts = {name: int(d[name].eq('+').sum()) for name in flags}
clean = d.loc[~d[list(flags)].eq('+').any(axis=1)].copy()
# Zero LFQ intensity means not quantified; do not turn it into a measured zero.
x = np.log2(clean[cols].astype(float).replace(0.0, np.nan))
assert np.isfinite(x.to_numpy()[~np.isnan(x.to_numpy())]).all()
organism = clean['Fasta headers'].fillna('').str.extract(r'_([A-Z]+)\b')[0]
human = organism.eq('HUMAN')
complete = x.notna().all(axis=1)
anchor_rows = human & complete
assert anchor_rows.sum() > 100
# The constant human component anchors each sample independently, rather than
# normalizing globally against a proteome with an intentionally changed spike-in.
anchors = x.loc[anchor_rows].median(axis=0)
y = x.sub(anchors, axis=1)
# Subtract the remaining median H-L bias of matched complete human proteins.
residual = (y.loc[anchor_rows, cols[:3]].mean(axis=1)
            - y.loc[anchor_rows, cols[3:]].mean(axis=1)).median()
y.loc[:, cols[:3]] = y.loc[:, cols[:3]] - residual
nh = y[cols[:3]].notna().sum(axis=1)
nl = y[cols[3:]].notna().sum(axis=1)
tested = (nh >= 2) & (nl >= 2)
z = y.loc[tested]
nh = nh.loc[tested].to_numpy()
nl = nl.loc[tested].to_numpy()
hmean = z[cols[:3]].mean(axis=1)
lmean = z[cols[3:]].mean(axis=1)
fc = (hmean - lmean).to_numpy()
sse = ((z[cols[:3]].sub(hmean, axis=0) ** 2).sum(axis=1)
       + (z[cols[3:]].sub(lmean, axis=0) ** 2).sum(axis=1)).to_numpy()
df = nh + nl - 2
s2 = sse / df
# Empirical Bayes: fit a scaled inverse-chi-square prior from log residual
# variances for the complete cases (all have residual df=4). The log-variance
# moment estimator deconvolves chi-square sampling variance.
log_s2 = np.log(s2[df == 4])
excess = max(float(np.var(log_s2, ddof=1) - special.polygamma(1, 2)), 0.003)
df_prior = 2 * optimize.brentq(
    lambda shape: special.polygamma(1, shape) - excess, 0.01, 10000)
s2_prior = np.exp(np.mean(log_s2) - special.digamma(2) + np.log(2)
                  + special.digamma(df_prior / 2) - np.log(df_prior / 2))
posterior = (df_prior * s2_prior + df * s2) / (df_prior + df)
t = fc / np.sqrt(posterior * (1 / nh + 1 / nl))
p = 2 * stats.t.sf(np.abs(t), df_prior + df)
q = multipletests(p, method='fdr_bh')[1]
sig = (q < FDR) & (np.abs(fc) >= MIN_ABS_LOG2FC)
result = pd.DataFrame({'protein_id':clean.loc[tested, 'Protein IDs'].to_numpy(),
                       'log2fc':fc, 'p_value':p, 'adj_p_value':q,
                       'significant':sig})
result.to_csv(OUT / 'de_results.csv', index=False)
manifest = {
    'total_protein_groups':int(len(d)),
    'removed_reverse':counts['Reverse'],
    'removed_contaminant':counts['Contaminant'],
    'removed_only_identified_by_site':counts['Only identified by site'],
    'protein_groups_after_cleaning':int(len(clean)),
    'proteins_tested':int(len(result)),
    'n_significant':int(sig.sum()),
    'fdr_threshold':FDR,
    'fold_change_cutoff':MIN_ABS_LOG2FC,
    'intensity_columns_used':', '.join(cols) + ' (MaxQuant LFQ; positive values only)',
    'filtering_rule':'Test only clean protein groups with positive LFQ intensities in at least 2 of 3 H and at least 2 of 3 L runs; zero or blank is missing, not quantified. No significance test for others.',
    'normalization_method':'Log2 LFQ; subtract per-run median of protein groups identified as human and observed in all 6 samples (human protein amount fixed by design); subtract remaining median H-minus-L of these same complete human groups from each H run. Avoid whole-proteome scaling because E. coli mass intentionally changes.',
    'imputation_method':'none',
    'test_method':f'Independent-group two-sided empirical-Bayes moderated pooled-variance t test on log2 LFQ values, n=2-3 per group, residual df=nH+nL-2; prior variance from log-variance moments of 6-run complete tested groups (prior df={df_prior:.6g}, prior variance={s2_prior:.6g}); BH correction across all tested groups; significant when adjusted p < {FDR} and absolute log2FC >= {MIN_ABS_LOG2FC}.',
    'processing_order':'Read input -> remove + reverse, contaminant and only-by-site rows (union) -> zero LFQ to missing -> log2 -> normalize each run to complete human anchor and residual H-L offset -> retain >=2 valid runs per condition -> estimate H-L log2FC and moderated t p-values -> BH-adjust over tested groups -> apply FDR and fold-change cutoffs.'
}
(OUT / 'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
orig = x.notna().sum()
sp_test = organism.loc[tested]
report = f'''Input: {SOURCE}\nRows: {len(d)}; independently flagged reverse {counts['Reverse']}, contaminant {counts['Contaminant']}, site-only {counts['Only identified by site']}; union removed {len(d)-len(clean)}; clean {len(clean)}.\n\nLFQ positive detections by run: {orig.to_dict()}\nHuman complete-case normalization anchor rows: {int(anchor_rows.sum())}; per-run log2 medians: {anchors.round(4).to_dict()}; residual median H-L human offset removed: {residual:.4f}. The human component is fixed by design, whereas whole-proteome median normalization would be confounded by the E. coli spike.\n\nTested {len(result)} groups (>=2 measured LFQ values in each condition, no imputation); excluded {len(clean)-len(result)} clean groups for insufficient coverage. Complete-case tested: {int(tested.sum()-((~complete)&tested).sum())}. Log2 fold change is mean normalized log2(H) minus mean normalized log2(L).\n\nTwo-sided empirical-Bayes moderated t test with shared variance prior (df0={df_prior:.4f}, s0^2={s2_prior:.5f}); BH FDR {FDR}, plus |log2FC| >= {MIN_ABS_LOG2FC} (twofold minimum). Called {int(sig.sum())} groups. Observed LFQ fold-change quantiles among tested proteins: {dict(zip(('5%','25%','50%','75%','95%'),[float(v) for v in np.quantile(fc,[.05,.25,.5,.75,.95]).round(3)]))}.\n\nDescriptive QC, not labels used to assign significance: annotated human tested {int(sp_test.eq('HUMAN').sum())}, called {int((sig&sp_test.eq('HUMAN').to_numpy()).sum())}; annotated E. coli tested {int(sp_test.eq('ECOLI').sum())}, called {int((sig&sp_test.eq('ECOLI').to_numpy()).sum())}; median E. coli tested log2FC {float(np.median(fc[sp_test.eq('ECOLI').to_numpy()])):.3f}. LFQ complete-case human raw log2 H-L median was approximately -0.524, so anchoring is important. Raw Intensity was inspected as a diagnostic but not included in the final inferential analysis: more groups quantified but noticeably greater human log2FC dispersion (MAD ~0.317 vs ~0.192 for LFQ complete cases).\n\nCaveats: LFQ missingness can be abundance-dependent, so excluding proteins missing in a condition sacrifices detection and may bias near-limit effects. The variance prior pools proteins and assumes exchangeable residual variances; the BH guarantee requires appropriate p-value behavior and dependence assumptions. Even after normalization and a twofold cutoff, some constant-human proteins are called; these may reflect peptide-sharing, interference, batch effects, or model miscalibration and are not validated biological changes. Three runs per condition limit variance estimation. Protein groups need not map one-to-one to gene products. No external benchmark or publication results were used.\n\nEnvironment: pandas {pd.__version__}; numpy {np.__version__}; scipy {__import__('scipy').__version__}; statsmodels {__import__('statsmodels').__version__}.\n'''
(OUT / 'analysis_report.txt').write_text(report)
print(json.dumps({k:manifest[k] for k in ('total_protein_groups','protein_groups_after_cleaning','proteins_tested','n_significant')},indent=2))
print('human calls',int((sig&sp_test.eq('HUMAN').to_numpy()).sum()),'E. coli calls',int((sig&sp_test.eq('ECOLI').to_numpy()).sum()))
