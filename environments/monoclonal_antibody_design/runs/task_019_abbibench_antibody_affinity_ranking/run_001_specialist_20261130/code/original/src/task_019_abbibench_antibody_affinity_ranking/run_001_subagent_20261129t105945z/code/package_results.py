#!/usr/bin/env python3
"""PACK-01: write canonical deliverables from frozen scores and evaluation.

Does NOT recompute or alter any score. Uses the frozen shortlists and the
evaluation_full.json produced after the label join.
"""
import json, os, hashlib
from datetime import datetime, timezone
import pandas as pd

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ROOT = os.path.abspath(os.path.join(BASE, '..', '..', '..'))
SRC = os.path.join(ROOT, 'src', 'task_019_abbibench_antibody_affinity_ranking',
                   'run_001_subagent_20261129T105945Z', 'inputs')
RES = os.path.join(ROOT, 'results', 'task_019_abbibench_antibody_affinity_ranking',
                   'run_001_subagent_20261129T105945Z')
RAW = os.path.join(RES, 'raw')
frozen = json.load(open(os.path.join(RAW, 'frozen_scores_and_shortlists.json')))
ev = json.load(open(os.path.join(RAW, 'evaluation_full.json')))
panel = pd.read_csv(os.path.join(SRC, 'panel_unlabeled.csv'))

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

# candidates.csv: full inventory with frozen scores per model and status
rows = []
score_maps = {m: {e['candidate_id']: e['score'] for e in d['entries']}
              for m, d in frozen['models'].items()}
for r in panel.itertuples(index=False):
    row = {'candidate_id': r.row_id, 'construct_class': r.variant_class,
           'heavy_mutations_vs_parent': r.heavy_mutations_vs_parent,
           'light_mutations_vs_parent': r.light_mutations_vs_parent,
           'is_wt_control': r.row_id == '5a12_ang2_0000'}
    for m in score_maps:
        s = score_maps[m].get(r.row_id)
        row[m + '_score'] = s
        row[m + '_status'] = 'scored' if s is not None else 'failed'
    rows.append(row)
pd.DataFrame(rows).to_csv(os.path.join(RES, 'candidates.csv'), index=False)

# shortlist.csv: all three frozen top-20 lists, unchanged
srows = []
for model, lst in frozen['shortlists'].items():
    for e in lst:
        srows.append({'model_id': model, 'rank': e['rank'], 'candidate_id': e['candidate_id'],
                      'construct_class': e['construct_class'], 'score': e['score'],
                      'selection_rule': e['selection_rule'], 'frozen_utc': frozen['frozen_utc']})
pd.DataFrame(srows).to_csv(os.path.join(RES, 'shortlist.csv'), index=False)

# sequences.fasta: complete paired VH/VL for every panel candidate
with open(os.path.join(RES, 'sequences.fasta'), 'w') as fh:
    for r in panel.itertuples(index=False):
        fh.write(f'>{r.row_id}|{r.variant_class}|VH\n{r.heavy_chain_seq}\n')
        fh.write(f'>{r.row_id}|{r.variant_class}|VL\n{r.light_chain_seq}\n')

# run.json
pm = ev['per_model']
run = {
    'schema': 'antibody_assessment_bundle_v1',
    'task_id': 'task_019_abbibench_antibody_affinity_ranking',
    'run_id': 'run_001_subagent_20261129T105945Z',
    'completed_utc': datetime.now(timezone.utc).isoformat(),
    'assay': '5a12_ang2', 'target': 'human angiopoietin-2 (ANGPT2)', 'reference_antibody': '5A12',
    'template': {'pdb': '4ZFG', 'file': 'src/.../inputs/raw_download/4zfg_hla.pdb',
                 'sha256': 'e91684c81f5961d9582dc65875a7bbd749deba1ed24d408decdd5f5cd6cf0359',
                 'chain_order': ['H', 'L', 'A'], 'antigen_chain': 'A'},
    'dataset': {'repo': 'AbBibench/Antibody_Binding_Benchmark_Dataset',
                'revision': 'faf24605f72dbc9e76c3c4cbf3f944e94394a1c3',
                'panel_unlabeled_sha256': 'b827c61375759b273ac455ec0b1ccc1b65d192d8caf985fddf846d014e20c8ab',
                'labels_quarantined_sha256': ev['labels_sha256'],
                'rows': 944, 'mutants': 943, 'wt_control': '5a12_ang2_0000'},
    'freeze': {'scoring_protocol': 'src/.../inputs/scoring_protocol_FROZEN.json',
               'scores_and_shortlists_sha256': ev['frozen_snapshot_sha256'],
               'frozen_utc': frozen['frozen_utc'], 'tie_rule': 'lexicographic candidate_id ascending',
               'score_direction': 'higher=stronger'},
    'score_definitions': {
        'ProteinMPNN': {'tool': 'pinned AbBiBench dual-chain ProteinMPNN', 'revision': '85645eaa94418034ee6ef6e21666b683c142fa02', 'weights': 'v_48_020.pt', 'seed': 42},
        'ESM-IF1': {'tool': 'pinned AbBiBench ESM-IF', 'revision': '85645eaa94418034ee6ef6e21666b683c142fa02', 'weights_sha256': 'be4ba36edec22a9bfaa4946ff6b2815f1f19d8a3d7e0eada8b796d5a0eae9fd4'},
        'AntiFold': {'tool': 'pinned AbBiBench AntiFold', 'revision': '85645eaa94418034ee6ef6e21666b683c142fa02', 'weights_sha256': 'd5c442fa0372c28f4d0026d2f551b6f8ba7e7a127cb6837813a88093ed233e9e'}},
    'stages': ['PREP00 (paired panel + template offset validation)',
               'SCORE_MPNN / SCORE_ESMIF / SCORE_ANTIFOLD (full 944-row panel)',
               'FREEZE02 (scores + deterministic top-20 before label join)',
               'EVAL01 (label join + Spearman rho + coverage)',
               'PACK01 (canonical deliverables)'],
    'outcome': {'spearman_rho': {m: v['spearman_rho'] for m, v in pm.items()},
                'matched_n': {m: v['matched'] for m, v in pm.items()},
                'common_population_n': ev['common_population_size']},
    'label_isolation': {'status': 'frozen scores joined to held-out labels only after FREEZE02',
                        'prior_exposure': 'see src/.../inputs/LABEL_EXPOSURE_NOTE.md; strict end-to-end blinding not claimed'},
    'artifacts': {'candidates.csv': sha(os.path.join(RES, 'candidates.csv')),
                  'shortlist.csv': sha(os.path.join(RES, 'shortlist.csv')),
                  'sequences.fasta': sha(os.path.join(RES, 'sequences.fasta')),
                  'metrics.csv': sha(os.path.join(RES, 'metrics.csv')),
                  'benchmark_comparison.csv': sha(os.path.join(RES, 'benchmark_comparison.csv'))}}
json.dump(run, open(os.path.join(RES, 'run.json'), 'w'), indent=2)
print(json.dumps({'run.json': 'written', 'candidates': len(rows), 'shortlist_rows': len(srows),
                  'fasta_records': len(panel) * 2}, indent=2))
