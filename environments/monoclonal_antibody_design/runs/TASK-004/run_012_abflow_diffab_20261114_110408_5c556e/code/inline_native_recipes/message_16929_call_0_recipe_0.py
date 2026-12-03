import json
g30 = json.load(open('run_5bv7_abflow/gen_g30/metrics_per_candidate.json'))
one = json.load(open('run_5bv7_abflow/gen_1shot/metrics_per_candidate.json'))
keys = ['AAR H3','CAAR H3','RMSD(CA) CDRH3 aligned','TMscore','LDDT','DockQ']
print(f"{'metric':26s} {'best-of-32':>10s}  {'argmax':14s} {'1-shot':>8s} {'pool-mean':>9s}")
import numpy as np
for k in keys:
    vals = [(r[k], r['candidate_id']) for r in g30]
    v, c = min(vals) if 'RMSD' in k else max(vals)
    mean = np.mean([r[k] for r in g30])
    print(f'{k:26s} {v:10.4f}  {c:14s} {one[0][k]:8.4f} {mean:9.4f}')
r1 = [r for r in g30 if r['frozen_rank'] == 1][0]
print('\nfrozen rank-1 (pmets-selected, pose-blind):')
print({k: round(r1[k], 4) for k in keys})
print('rank-1 candidate:', r1['candidate_id'])
# distribution of metrics across the 4 sequence modes
from collections import defaultdict
seq_metrics = defaultdict(list)
for r in g30:
    seq_metrics[r['candidate_id']] = r
# unique H3 sequences -> per-mode metrics (first occurrence)
seen = {}
for r in g30:
    pass
