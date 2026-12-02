#!/usr/bin/env python3
"""EVAL-01: join held-out log enrichment AFTER scores/top20 are frozen.

Reads the frozen snapshot (scores, ranks) and the quarantined label table, computes
Spearman rho with bootstrap CI, coverage counts, common-population comparisons and
writes metrics.csv / benchmark_comparison.csv / raw/evaluation_full.json.
The label values are used here for evaluation only; no scores are changed.
"""
import json, os, math, hashlib
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ROOT = os.path.abspath(os.path.join(BASE, '..', '..', '..'))
RES = os.path.join(ROOT, 'results', 'task_019_abbibench_antibody_affinity_ranking',
                   'run_001_subagent_20261129T105945Z')
RAW = os.path.join(RES, 'raw')
FROZEN = os.path.join(RAW, 'frozen_scores_and_shortlists.json')
LABELS = os.path.join(BASE, 'inputs', 'evaluation_labels_QUARANTINED.csv')
WT = '5a12_ang2_0000'
BOOT, SEED = 1000, 20261129
PUBLISHED = {'ProteinMPNN': 0.13, 'ESM-IF1': 0.13, 'AntiFold': 0.18}

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

frozen = json.load(open(FROZEN))
labels = pd.read_csv(LABELS)
assert len(labels.columns.intersection({'score', 'log-likelihood'})) == 0, 'label file contaminated with scores'
assert labels.row_id.is_unique, 'label join key not one-to-one'
label_map = dict(zip(labels.row_id, labels.binding_score_log_enrichment))
assert all(e['candidate_id'] in label_map for m in frozen['models'].values() for e in m['entries']), 'unmatched candidate'

def boot_ci(x, y, n=BOOT, seed=SEED):
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n):
        idx = rng.integers(0, len(x), len(x))
        if len(np.unique(x[idx])) < 2 or len(np.unique(y[idx])) < 2:
            continue
        vals.append(spearmanr(x[idx], y[idx]).statistic)
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5)), len(vals))

per_model = {}
matched_sets = {}
for model, m in frozen['models'].items():
    scored = [e for e in m['entries'] if e['score'] is not None and e['candidate_id'] != WT]
    matched = [e for e in scored if e['candidate_id'] in label_map]
    x = np.array([e['score'] for e in matched], dtype=float)
    y = np.array([label_map[e['candidate_id']] for e in matched], dtype=float)
    rho = float(spearmanr(x, y).statistic)
    ci_lo, ci_hi, nboot = boot_ci(x, y)
    matched_sets[model] = set(e['candidate_id'] for e in matched)
    per_model[model] = {
        'scheduled': m['scheduled'], 'scored': m['scored'], 'failed': m['failed'],
        'by_class': m['by_class'],
        'matched': len(matched), 'excluded_wt': 1,
        'unmatched': sum(1 for e in m['entries'] if e['candidate_id'] not in label_map),
        'spearman_rho': rho, 'ci95_low': ci_lo, 'ci95_high': ci_hi,
        'bootstrap_resamples_used': nboot, 'bootstrap_seed': SEED,
        'wt_control_score': next(e['score'] for e in m['entries'] if e['candidate_id'] == WT),
        'wt_control_label': label_map[WT],
    }

common = set.intersection(*matched_sets.values())
common_stats = {}
for model, m in frozen['models'].items():
    sub = [e for e in m['entries'] if e['candidate_id'] in common and e['score'] is not None]
    x = np.array([e['score'] for e in sub]); y = np.array([label_map[e['candidate_id']] for e in sub])
    common_stats[model] = {'n': len(sub), 'spearman_rho': float(spearmanr(x, y).statistic)}

out = {'evaluated_utc': datetime.now(timezone.utc).isoformat(),
       'frozen_snapshot_sha256': sha(FROZEN), 'labels_sha256': sha(LABELS),
       'wt_control_excluded': True, 'per_model': per_model,
       'common_population_size': len(common), 'common_population_rho': common_stats,
       'published_source_reported': PUBLISHED}
json.dump(out, open(os.path.join(RAW, 'evaluation_full.json'), 'w'), indent=2)

# metrics.csv
rows = []
for model, v in per_model.items():
    rows += [
        {'model_id': model, 'metric': 'Spearman rho', 'value': v['spearman_rho'], 'unit': 'rho',
         'population': 'eligible matched mutants (WT excluded)', 'n': v['matched'],
         'definition': 'frozen score vs source log enrichment (as-is)', 'basis': 'computed'},
        {'model_id': model, 'metric': 'Spearman rho 95% CI low', 'value': v['ci95_low'], 'unit': 'rho',
         'population': 'bootstrap of matched mutants', 'n': v['bootstrap_resamples_used'],
         'definition': '2.5 percentile of 1000 bootstrap resamples, seed 20261129', 'basis': 'computed'},
        {'model_id': model, 'metric': 'Spearman rho 95% CI high', 'value': v['ci95_high'], 'unit': 'rho',
         'population': 'bootstrap of matched mutants', 'n': v['bootstrap_resamples_used'],
         'definition': '97.5 percentile of 1000 bootstrap resamples, seed 20261129', 'basis': 'computed'},
        {'model_id': model, 'metric': 'coverage scored', 'value': v['scored'], 'unit': 'rows',
         'population': '944 scheduled rows', 'n': v['scored'], 'definition': 'finite frozen score', 'basis': 'computed'},
        {'model_id': model, 'metric': 'coverage matched', 'value': v['matched'], 'unit': 'rows',
         'population': 'eligible scored rows', 'n': v['matched'], 'definition': 'one-to-one join by candidate_id', 'basis': 'computed'},
        {'model_id': model, 'metric': 'failed scores', 'value': v['failed'], 'unit': 'rows',
         'population': '944 scheduled rows', 'n': v['failed'], 'definition': 'non-finite score', 'basis': 'computed'},
    ]
pd.DataFrame(rows).to_csv(os.path.join(RES, 'metrics.csv'), index=False)

# benchmark_comparison.csv
brows = []
for model in PUBLISHED:
    brows.append({'model_id': model, 'assay': '5a12_ang2', 'endpoint': 'Spearman rho',
                  'source_reported_value': PUBLISHED[model], 'computed_value': per_model[model]['spearman_rho'],
                  'computed_ci95_low': per_model[model]['ci95_low'], 'computed_ci95_high': per_model[model]['ci95_high'],
                  'computed_n': per_model[model]['matched'],
                  'source_basis': 'AbBiBench manuscript v3 Figure 3a (two-decimal printed value)',
                  'computed_basis': 'computed from frozen scores vs source log enrichment',
                  'comparability': 'conditionally comparable; assay-specific but populations/method implementation may differ',
                  'precision_at_k': 'not applicable (no direct-Kd labels)'})
pd.DataFrame(brows).to_csv(os.path.join(RES, 'benchmark_comparison.csv'), index=False)
print(json.dumps({'spearman': {m: v['spearman_rho'] for m, v in per_model.items()},
                  'n': {m: v['matched'] for m, v in per_model.items()},
                  'common_n': len(common),
                  'common_rho': {m: v['spearman_rho'] for m, v in common_stats.items()}}, indent=2))
