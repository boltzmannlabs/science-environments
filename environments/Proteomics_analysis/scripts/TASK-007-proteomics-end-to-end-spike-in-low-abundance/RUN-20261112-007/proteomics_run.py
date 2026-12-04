"""Reproducible local analysis of the supplied MaxQuant proteinGroups table."""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007")))

import json
import warnings
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.special import digamma, polygamma
from scipy.stats import t
import scipy

ROOT = _PROTEOMICS_ROOT
OUT = _PROTEOMICS_OUTPUT
DATA = _PROTEOMICS_INPUT
FDR = 0.05
FC_CUTOFF = 1.0
CONTRASTS = {'C1': (25000, 2500), 'C2': (5000, 500), 'C3': (2500, 500)}
FLAGS = ['Reverse', 'Potential contaminant', 'Only identified by site']
raw = pd.read_csv(DATA, sep='\t', low_memory=False, dtype={'Protein IDs': str})
assert len(raw['Protein IDs']) == len(raw) and raw['Protein IDs'].notna().all()
removed = {key: int(raw[key].eq('+').sum()) for key in FLAGS}
clean = raw.loc[~raw[FLAGS].eq('+').any(axis=1)].reset_index(drop=True)
assert not clean['Protein IDs'].duplicated().any()
samples = [c for c in clean.columns if c.startswith('LFQ intensity ')]
assert len(samples) == 27
intensities = clean[samples].astype(float)
assert (intensities >= 0).all().all()
log = np.log2(intensities.replace(0, np.nan))
ups = clean['Fasta headers'].fillna('').str.contains('_UPS', regex=False).to_numpy()
# Reference proteins are selected by detection stability, not by test results.
reference = (~ups) & log.notna().sum(axis=1).ge(24).to_numpy()
assert reference.sum() > 100
sample_medians = log.loc[reference].median(axis=0)
log = log.subtract(sample_medians, axis='columns').add(sample_medians.median())

def group(amount):
    return log[[f'LFQ intensity {amount}amol_{rep}' for rep in (1, 2, 3)]].to_numpy()

def bh_adjust(pvalues):
    order = np.argsort(pvalues)
    q = np.empty(len(pvalues))
    adjusted = np.minimum.accumulate((pvalues[order] * len(pvalues) / np.arange(1, len(pvalues) + 1))[::-1])[::-1]
    q[order] = np.clip(adjusted, 0, 1)
    return q

records = []
details = []
for contrast, (higher, lower) in CONTRASTS.items():
    a, b = group(higher), group(lower)
    na, nb = np.isfinite(a).sum(axis=1), np.isfinite(b).sum(axis=1)
    testable = (na >= 2) & (nb >= 2)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', category=RuntimeWarning)
        am, bm = np.nanmean(a, axis=1), np.nanmean(b, axis=1)
    diff = am - bm
    df = na + nb - 2
    ss = np.nansum((a - am[:, None])**2, axis=1) + np.nansum((b - bm[:, None])**2, axis=1)
    s2 = np.divide(ss, df, out=np.full(len(df), np.nan), where=df > 0)
    # Empirical-Bayes inverse-chi-square variance prior, using within-condition
    # residuals only (no assumption of constant mean across spike levels).
    fit = testable & np.isfinite(s2) & (s2 > 0)
    x = np.log(s2[fit]) - digamma(df[fit]/2) + np.log(df[fit]/2)
    spread = max(float(np.var(x, ddof=1) - np.mean(polygamma(1, df[fit]/2))), 1e-6)
    prior_df = float(brentq(lambda z: float(polygamma(1, z/2)) - spread, 0.0001, 2e6))
    prior_var = float(np.exp(np.mean(x) + digamma(prior_df/2) - np.log(prior_df/2)))
    ix = np.flatnonzero(testable)
    post_var = (prior_df * prior_var + df[ix] * s2[ix]) / (prior_df + df[ix])
    tstat = diff[ix] / np.sqrt(post_var * (1/na[ix] + 1/nb[ix]))
    pvals = 2*t.sf(np.abs(tstat), prior_df + df[ix])
    assert np.isfinite(pvals).all()
    qvals = bh_adjust(pvals)
    for idx, pval, qval in zip(ix, pvals, qvals):
        records.append({'contrast': contrast, 'protein_id': clean.at[idx, 'Protein IDs'],
                        'log2fc': float(diff[idx]), 'p_value': float(pval),
                        'adj_p_value': float(qval), 'significant': bool(qval <= FDR and abs(diff[idx]) >= FC_CUTOFF),
                        'call_basis': 'test'})
    # Detection-only cases have no finite two-sided fold change or test p-value.
    # High-dose consistency is a QC gate for non-detections, not a fold-change estimate.
    absence = ((na == 3) & (nb == 0)) | ((na == 0) & (nb == 3))
    high_confirmation = np.logical_and.reduce([np.isfinite(group(lev)).all(axis=1)
                                               for lev in (12500, 25000, 50000)])
    for idx in np.flatnonzero(absence):
        significant = bool(na[idx] == 3 and nb[idx] == 0 and high_confirmation[idx])
        records.append({'contrast': contrast, 'protein_id': clean.at[idx, 'Protein IDs'],
                        'log2fc': np.nan, 'p_value': np.nan, 'adj_p_value': np.nan,
                        'significant': significant, 'call_basis': 'presence_absence'})
    details.append((contrast, int(testable.sum()), int(absence.sum()),
                    int(((na == 3) & (nb == 0) & high_confirmation).sum()),
                    int((testable & ups).sum()), prior_df, np.sqrt(prior_var)))

result = pd.DataFrame.from_records(records, columns=['contrast','protein_id','log2fc','p_value','adj_p_value','significant','call_basis'])
assert not result.duplicated(['contrast', 'protein_id']).any()
assert result.loc[result.call_basis.eq('test'), ['log2fc','p_value','adj_p_value']].notna().all().all()
assert result.loc[result.call_basis.eq('presence_absence'), ['log2fc','p_value','adj_p_value']].isna().all().all()
assert result.groupby('contrast').size().ge(1).all()
assessed = {c: int(result.contrast.eq(c).sum()) for c in CONTRASTS}
sig = {c: int((result.contrast.eq(c) & result.significant).sum()) for c in CONTRASTS}
manifest = {
    'total_protein_groups': int(len(raw)),
    'removed_reverse': removed['Reverse'],
    'removed_contaminant': removed['Potential contaminant'],
    'removed_only_identified_by_site': removed['Only identified by site'],
    'protein_groups_after_cleaning': int(len(clean)),
    'proteins_assessed': assessed,
    'n_significant': sig,
    'fdr_threshold': FDR,
    'fold_change_cutoff': FC_CUTOFF,
    'intensity_columns_used': 'All 27 LFQ intensity <amount>amol_<replicate> columns: six specified contrast columns per comparison; all 27 for stable yeast-reference sample-median normalization; 12500, 25000 and 50000 amol for presence-only high-dose consistency QC.',
    'filtering_rule': 'Remove union of MaxQuant Reverse, Potential contaminant and Only identified by site (+). For tests require >=2 positive LFQ values per condition. Additionally assess complete 3/0 or 0/3 detection patterns separately; remaining rows not assessed.',
    'missing_value_strategy': 'Treat zero LFQ intensities as undetected (NaN), not measured zeros; never impute. Tests use observed replicates only. Presence-only results have empty numeric fields.',
    'normalization_method': 'Log2 transform positive LFQ intensities, then subtract per-sample median among non-UPS groups detected in at least 24 of 27 runs; add grand median of sample medians. Reference selected independently of contrast outcomes.',
    'test_method': 'Two-sided independent-groups pooled-variance t test with inverse-chi-square empirical-Bayes variance moderation fit independently per contrast via residual-log-variance moments; BH adjustment within each contrast over all tested groups. Significant if adjusted p<=0.05 AND absolute log2 fold change >=1.',
    'presence_absence_rule': 'In either-direction 3/0 detections assess as presence_absence, with significant positive-direction call only if higher group detected in all 3, lower group absent in all 3, AND detected in all 3 replicates at each 12500, 25000, 50000 amol (external levels used only for detection reliability QC); reverse 0/3 and failed QC remain not significant. Presence calls have no numeric FC/p and are not included in BH family; their empirical FDR is not guaranteed by the stated test threshold.',
    'processing_order': 'Read original TSV -> remove union of three MaxQuant flags -> map zero LFQ values to missing -> identify stable non-UPS reference by global detection count -> log2 transform -> sample-median normalize -> per contrast assess replicate detection -> moderated t tests where >=2 per condition -> BH-adjust tests and apply FC cutoff -> assess disjoint complete presence/absence cases with high-dose detection QC -> write and validate artifacts.'
}
OUT.mkdir(parents=True, exist_ok=True)
result.to_csv(OUT / 'de_results.csv', index=False, float_format='%.12g')
(OUT / 'run_manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
lines = [
 'Input: '+str(DATA),
 f'Rows: {len(raw)} raw; {len(clean)} after union of MaxQuant flags. Flags counted individually (overlap is possible): {removed}.',
 f'LFQ zeros treated as non-detection; 27 runs, 3 replicates at each of 9 amounts. Cleaned _UPS annotation used for QC/reference selection only: {sum(ups)} rows.',
 f'Stable non-UPS normalization references (>=24 positive runs): {sum(reference)}. Median sample correction range on log2 scale: {sample_medians.max()-sample_medians.min():.3f}.',
 'Each contrast compares only its two sample groups; others supply reference medians and high-dose detection QC.',
 'Unit: log2 LFQ intensity; observed log2FC = higher-minus-lower sample means. No known expected spike-in ratio used to set calls or rescale effect estimates.',
 f'Two-sided empirical-Bayes moderated pooled t; per-contrast BH <= {FDR} plus |log2FC| >= {FC_CUTOFF}. Presence-only discoveries have no p-value or finite fold change and are not statistically FDR controlled.',
 'Test eligibility: >=2 observed replicates in each arm. Presence eligibility: 3/0 or 0/3 detected. Sparse other patterns are not assessed.',
 'High-dose 12500/25000/50000amol complete detection is required for a positive-direction presence-only discovery to limit stochastic missingness. This QC rule may miss genuine low-signal proteins.',
 'Observed results (testable; presence assessed; presence called; tested UPS; total significant [test/presence]):'
]
for contrast, nt, npres, ncalled, nu, pd0, pscale in details:
    sub = result[result.contrast.eq(contrast)]
    called = sub[sub.significant]
    lines.append(f'  {contrast}: {nt}; {npres}; {ncalled}; {nu}; {len(called)} [{sum(called.call_basis.eq("test"))}/{sum(called.call_basis.eq("presence_absence"))}]. Prior df={pd0:.2f}, prior SD={pscale:.4f}.')
    lines.append(f'    Annotation QC among calls: {sum(called.protein_id.isin(clean.loc[ups,"Protein IDs"]))} marked _UPS and {sum(~called.protein_id.isin(clean.loc[ups,"Protein IDs"]))} other groups; annotation was not a direct calling criterion.')
lines += [
 'Caveats: Three technical replicates, shared peptide/protein-group ambiguity and intensity-dependent left censoring constrain sensitivity and precision. Variance shrinkage assumes exchangeability of protein residual variances; tested BH FDR does not extend to the untested presence rule or jointly across contrasts. Dataset-specific detection QC does not guarantee generalization.',
 f'Local software: Python/pandas {pd.__version__}; NumPy {np.__version__}; SciPy {scipy.__version__}.',
 'Evidence: provided proteinGroups.txt and task description only; no publication, reference calls or external dataset accessed.'
]
(OUT / 'analysis_report.txt').write_text('\n'.join(lines)+'\n')
print(json.dumps({'manifest_counts': {k:manifest[k] for k in ['total_protein_groups','protein_groups_after_cleaning','proteins_assessed','n_significant']},'details':details,'output':str(OUT)}, indent=2))
