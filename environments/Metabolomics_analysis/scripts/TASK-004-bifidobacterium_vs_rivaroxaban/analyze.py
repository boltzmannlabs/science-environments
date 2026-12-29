"""Local, reproducible R versus RB analysis of supplied MTBLS15531 snapshot."""
from pathlib import Path
import csv
import numpy as np
from scipy.stats import ttest_ind

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / 'input'
RESULTS = ROOT / 'results'
R_LABEL = 'rivaroxaban'
RB_LABEL = 'rivaroxaban followed by live combined Bifidobacterium'


def bh(p):
    p = np.asarray(p, dtype=float)
    ranked = np.argsort(p)
    adjusted = np.empty_like(p)
    adjusted[ranked] = np.minimum.accumulate((p[ranked] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    return np.minimum(adjusted, 1)


def opls_vip(x, y):
    """One predictive and one orthogonal OPLS component; predictive-only VIP.

    Center/UV scale X externally; y is centered binary response. Orthogonal
    variation is extracted using the loading projected off predictive weight.
    """
    w = x.T @ y
    w /= np.linalg.norm(w)
    t = x @ w
    p = x.T @ t / (t @ t)
    wo = p - w * (w @ p)
    if np.linalg.norm(wo) > 1e-12:
        wo /= np.linalg.norm(wo)
        to = x @ wo
        if to @ to > 1e-12:
            po = x.T @ to / (to @ to)
            x = x - np.outer(to, po)
    wp = x.T @ y
    wp /= np.linalg.norm(wp)
    # For one predictive latent variable, explained-Y weighting cancels.
    return np.sqrt(x.shape[1]) * np.abs(wp)


sample_rows = list(csv.DictReader(open(next(INPUT.glob('s_*.txt')), encoding='utf-8-sig'), delimiter='\t'))
assay_files = sorted(INPUT.glob('a_*.txt'))
assert len(assay_files) == 2
samples = {label: [row['Sample Name'] for row in sample_rows if row['Factor Value[Treatment]'] == label and row['Characteristics[Sample type]'] == 'experimental sample'] for label in (R_LABEL, RB_LABEL)}
r, rb = samples[R_LABEL], samples[RB_LABEL]
assert len(r) == len(rb) == 4 and set(r).isdisjoint(rb)
names = r + rb
y = np.array([0.] * len(r) + [1.] * len(rb))
y -= y.mean()
all_rows = []
diagnostics = []
for assay in assay_files:
    assay_rows = list(csv.DictReader(open(assay, encoding='utf-8-sig'), delimiter='\t'))
    assay_names = {row['Sample Name'] for row in assay_rows}
    assert set(names).issubset(assay_names)
    maf_names = {row['Metabolite Assignment File'] for row in assay_rows if row['Sample Name'] in names}
    assert len(maf_names) == 1
    maf = INPUT / maf_names.pop()
    assert maf.is_file()
    mode = 'negative' if 'negative' in maf.name else 'positive'
    features = list(csv.DictReader(open(maf, encoding='utf-8-sig'), delimiter='\t'))
    assert set(names).issubset(features[0].keys())
    x = np.array([[float(row[s]) for row in features] for s in names], dtype=float)
    assert np.all(np.isfinite(x)) and np.all(x > 0)
    # Protocol describes supplied matrix as sum-normalized and log10 transformed.
    # Avoid repeated normalization/logging; tiny values are not imputed.
    mean = x.mean(axis=0)
    std = x.std(axis=0, ddof=1)
    keep = std > 1e-12
    xc = (x[:, keep] - mean[keep]) / std[keep]
    vip = opls_vip(xc, y)
    pvalues = ttest_ind(x[4:, keep], x[:4, keep], axis=0, equal_var=False).pvalue
    # Numerically stable log2(arithmetic mean(10**xRB)/arithmetic mean(10**xR)).
    # Input values are log10 already; exponentiation returns proportional raw intensity.
    fold = np.log2(np.mean(10.0 ** x[4:, keep], axis=0) / np.mean(10.0 ** x[:4, keep], axis=0))
    assert np.all(np.isfinite(vip)) and np.all(np.isfinite(pvalues)) and np.all(np.isfinite(fold))
    retained = np.flatnonzero(keep)
    for j, v, pv, fc in zip(retained, vip, pvalues, fold):
        feat = features[j]
        all_rows.append(dict(metabolite=feat['metabolite_identification'], database_identifier=feat['database_identifier'], formula=feat['chemical_formula'], mz=feat['mass_to_charge'], log2_fold_change=float(fc), p_value=float(pv), fdr='', vip=float(v), direction='up' if fc > 0 else 'down', ion_mode=mode))
    diagnostics.append((mode, len(features), len(retained), int((~keep).sum()), len(assay_rows)))
assert len(all_rows) > 0
fdr = bh([row['p_value'] for row in all_rows])
for row, q in zip(all_rows, fdr):
    row['fdr'] = float(q)
significant = [row for row in all_rows if row['vip'] > 1 and row['p_value'] < 0.05]
all_rows.sort(key=lambda row: (row['p_value'], -row['vip'], row['ion_mode'], row['metabolite']))
significant.sort(key=lambda row: (row['p_value'], -row['vip'], row['ion_mode'], row['metabolite']))
columns = ['metabolite', 'database_identifier', 'formula', 'mz', 'log2_fold_change', 'p_value', 'fdr', 'vip', 'direction', 'ion_mode']
for filename, rows in [('all_metabolites.csv', all_rows), ('differential_metabolites.csv', significant)]:
    with open(RESULTS / filename, 'w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)

up = sum(row['direction'] == 'up' for row in significant)
down = len(significant) - up
arms = [(label, sum(row['Factor Value[Treatment]'] == label for row in sample_rows)) for label in dict.fromkeys(row['Factor Value[Treatment]'] for row in sample_rows)]
report = ['# Probiotic effect during rivaroxaban treatment — MTBLS15531', '', '## Comparison and sample selection', '', 'Treatment arms in the sample sheet (biological samples):']
for arm, count in arms:
    if arm != 'pooled quality control':
        report.append(f'- {arm}: {count}')
report.extend(['', f'Additional pooled quality control samples: {dict(arms).get("pooled quality control", 0)} (excluded from all statistical analyses).', f'Compare {RB_LABEL} (RB: {", ".join(rb)}) to {R_LABEL} (R: {", ".join(r)}). Both arms lack antibiotic pretreatment and receive rivaroxaban; the distinguishing treatment is live combined Bifidobacterium. PBS controls and the antibiotic-pretreated arms address different contrasts and were excluded.', '', '## Methods and assumptions', '', '- Local inputs only: sample sheet, positive/negative assay sheets, MAFs and study investigation file; sample names joined through assay-sheet MAF links. MAF ion modes analyzed separately; ion_mode disambiguates features and the same named compound in different ion modes is not collapsed.', '- Assumption based on study data-transformation protocol: MAF abundance values already underwent 80% presence filtering, minimum-value imputation, sum normalization, QC RSD filtering and log10 transformation. Values were complete and strictly positive in the eight selected samples. We did not re-normalize, log again, impute or remove features by QC RSD; QC measurements on the logged scale cannot reconstruct the original-scale QC filtering. Constant features in the selected eight samples were excluded if any.', '- Unpaired, two-sided Welch two-sample t-test (unequal variance) on each feature’s supplied log10 abundances; four independent mice per arm assumed. P-values are nominal and BH FDR is computed across all tested features of both ion modes.', '- One predictive plus one orthogonal component OPLS-DA per ion mode: mean-center and unit-variance scale each feature across the eight selected animals; binary classes R=0, RB=1. Compute predictive weight from X-transpose times centered class label; remove one orthogonal component by projecting X on the loading perpendicular to the predictive weight, then recompute the predictive weight. Predictive-component VIP = sqrt(number of modeled features) × absolute normalized predictive weight. The same model fitted to all eight animals supplies descriptive VIP, not an independent validation of predictive performance.', '- Assumption for fold changes: invert the supplied log10 transformation (10^abundance) to obtain intensities proportional to the original linear scale, then calculate log2(arithmetic mean RB / arithmetic mean R). Ratios cancel a common multiplicative scale; no pseudocount was required. Positive log2 fold changes are up in RB.', '- Call significant only when both VIP > 1 and raw p < 0.05. FDR is reported for context but not used as a significance threshold. No causal claim follows from this observational metabolomic contrast alone; annotations are putative according to the investigation metadata.', '- Positive/negative rows are distinct LC-MS features, not necessarily distinct chemical entities; the CSVs contain the supplied annotations rather than structurally confirmed identifications.', '', '## Results', '', f'Tested {len(all_rows)} features across both ion modes; {len(significant)} met both nominal criteria ({up} up and {down} down in RB).'])
for mode, total, tested, dropped, n_assays in diagnostics:
    report.append(f'- {mode} mode: {total} MAF rows, {tested} tested, {dropped} excluded for no variation among selected samples; {n_assays} assay records.')
report += ['', 'Top 10 qualifying features by ascending raw p-value (ties: descending VIP):', '', '| metabolite | mode | log2 fold change (RB/R) | raw p | FDR | VIP | direction |', '| --- | --- | ---: | ---: | ---: | ---: | --- |']
for row in significant[:10]:
    label = row['metabolite'].replace('|', '\\|')
    report.append(f'| {label} | {row["ion_mode"]} | {row["log2_fold_change"]:.4f} | {row["p_value"]:.4g} | {row["fdr"]:.4g} | {row["vip"]:.3f} | {row["direction"]} |')
if not significant:
    report.append('No features met both thresholds.')
report += ['', 'Outputs: `all_metabolites.csv` has all tested ion-mode features; `differential_metabolites.csv` contains only features meeting the joint nominal criteria.', '']
(RESULTS / 'report.md').write_text('\n'.join(report), encoding='utf-8')
with open(RESULTS / 'run_log.md', 'a', encoding='utf-8') as handle:
    handle.write(f'- Ran `python results/analyze.py` on the local inputs; joined the eight R/RB samples via their assay MAF references, computed per-mode OPLS predictive VIP and Welch tests, inverse-log10 arithmetic-mean fold changes, BH adjustment across {len(all_rows)} rows, then saved CSV files and the report. Mode diagnostics (mode, input rows, tested, constant exclusions, assay rows): {diagnostics}. Joint threshold: {len(significant)} features ({up} up, {down} down).\n')
print('diagnostics', diagnostics)
print('tested', len(all_rows), 'significant', len(significant), 'up', up, 'down', down)
print('top', [(row['metabolite'], row['ion_mode'], row['p_value'], row['vip'],row['log2_fold_change']) for row in significant[:10]])
