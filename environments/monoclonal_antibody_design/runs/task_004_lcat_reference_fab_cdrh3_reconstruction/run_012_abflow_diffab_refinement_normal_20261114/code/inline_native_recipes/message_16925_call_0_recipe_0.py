import json
import numpy as np
g30 = json.load(open('run_5bv7_abflow/gen_g30/metrics_per_candidate.json'))
one = json.load(open('run_5bv7_abflow/gen_1shot/metrics_per_candidate.json'))
frozen = {r['candidate_id']: int(r['frozen_rank']) for r in (l.strip().split(',') for l in open('run_5bv7_abflow/gen_g30/shortlist_frozen.csv').readlines()[1:])}
# best-of-32 by each metric (supplementary, NOT the paper protocol)
keys = ['AAR H3','CAAR H3','RMSD(CA) CDRH3 aligned','TMscore','LDDT','DockQ']
print('metric            best-of-32   argmax cand      1-shot')
for k in keys:
    vals = [(r[k], r['candidate_id']) for r in g30]
    if 'RMSD' in k:
        v, c = min(vals)
    else:
        v, c = max(vals)
    print(f'{k:26s} {v:8.4f}   {c}   {one[0][k]:8.4f}')
# rank-1 frozen candidate metrics
r1 = [r for r in g30 if frozen.get(r.get('candidate_id')) == 1 or r.get('frozen_rank') == 1]
print('frozen rank-1 (pmets):', {k: round(r1[0][k],4) for k in keys} if r1 else 'check')
# AAR per unique sequence mode
from collections import Counter, defaultdict
h3_by_mode = defaultdict(list)
for r in g30:
    h3_by_mode[r['candidate_id']] = r
