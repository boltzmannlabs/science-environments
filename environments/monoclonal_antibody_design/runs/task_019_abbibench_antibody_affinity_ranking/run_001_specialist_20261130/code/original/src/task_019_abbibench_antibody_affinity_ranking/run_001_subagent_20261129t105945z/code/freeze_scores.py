#!/usr/bin/env python3
"""FREEZE-02: snapshot full-panel scores and deterministic top-20 shortlists.

Reads ONLY the three native score CSVs and the paired panel identity columns.
Never opens the label quarantine file. Asserts no label-bearing column exists.
"""
import json, os, math, hashlib
from datetime import datetime, timezone
import pandas as pd

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ROOT = os.path.abspath(os.path.join(BASE, '..', '..', '..'))
RES = os.path.join(ROOT, 'results', 'task_019_abbibench_antibody_affinity_ranking',
                   'run_001_subagent_20261129T105945Z')
RAW = os.path.join(RES, 'raw')
SCORES = {
    'ProteinMPNN': os.path.join(RAW, 'scores_ProteinMPNN.csv'),
    'ESM-IF1': os.path.join(RAW, 'scores_ESM-IF1.csv'),
    'AntiFold': os.path.join(RAW, 'scores_AntiFold.csv'),
}
LABEL_COLUMNS = {'binding_score', 'label', 'y', 'enrichment', 'binding_score_log_enrichment'}

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

frozen = {'frozen_utc': datetime.now(timezone.utc).isoformat(),
          'task_id': 'task_019_abbibench_antibody_affinity_ranking',
          'run_id': 'run_001_subagent_20261129T105945Z',
          'score_direction': 'higher_stronger',
          'tie_rule': 'lexicographic_ascending_candidate_id',
          'wt_control': '5a12_ang2_0000',
          'models': {}, 'shortlists': {}}

all_ids = None
for model, path in SCORES.items():
    if not os.path.isfile(path):
        raise SystemExit(f'MISSING score file: {path}')
    df = pd.read_csv(path)
    bad = LABEL_COLUMNS.intersection(df.columns)
    if bad:
        raise SystemExit(f'LABEL COLUMN LEAK in {path}: {bad}')
    required = {'candidate_id', 'construct_class', 'log-likelihood'}
    if not required.issubset(df.columns):
        raise SystemExit(f'missing required columns in {path}: {required - set(df.columns)}')
    ids = set(df.candidate_id)
    if all_ids is None:
        all_ids = ids
    elif ids != all_ids:
        raise SystemExit(f'candidate_id population differs for {model}')
    s = pd.to_numeric(df['log-likelihood'], errors='coerce')
    finite = s.notna() & (s != float('inf')) & (s != float('-inf'))
    entries = [{'candidate_id': r.candidate_id, 'construct_class': r.construct_class,
                'score': (float(s.iloc[i]) if finite.iloc[i] else None),
                'score_status': 'scored' if finite.iloc[i] else 'failed'}
               for i, r in enumerate(df.itertuples(index=False))]
    # deterministic top-20 from eligible finite mutants, excluding WT
    elig = [e for e in entries if e['score'] is not None and e['candidate_id'] != frozen['wt_control']]
    elig.sort(key=lambda e: (-e['score'], e['candidate_id']))
    top20 = elig[:20]
    frozen['models'][model] = {
        'score_file': os.path.relpath(path, ROOT), 'score_file_sha256': sha(path),
        'scheduled': len(df), 'scored': int(finite.sum()), 'failed': int((~finite).sum()),
        'by_class': df.construct_class.value_counts().to_dict(),
        'entries': entries,
    }
    frozen['shortlists'][model] = [
        {'rank': i + 1, 'candidate_id': e['candidate_id'], 'construct_class': e['construct_class'],
         'score': e['score'], 'model_id': model, 'selection_rule': frozen['tie_rule']}
        for i, e in enumerate(top20)]

frozen['common_all_models'] = len(all_ids)
out = os.path.join(RAW, 'frozen_scores_and_shortlists.json')
json.dump(frozen, open(out, 'w'), indent=2)
print(json.dumps({'frozen_utc': frozen['frozen_utc'], 'out': out,
                  'sha256': sha(out),
                  'models': {m: {'scheduled': v['scheduled'], 'scored': v['scored'], 'failed': v['failed']}
                             for m, v in frozen['models'].items()},
                  'top20_counts': {m: len(v) for m, v in frozen['shortlists'].items()}}, indent=2))
