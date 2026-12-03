import json
for f in ['parallel_lanes_analysis.json','candidate_eval_scores_v2.json','eval_candidates.json','rfab_structure_scores.json','agcdr_structure_scores.json']:
    try:
        d = json.load(open(f))
        s = json.dumps(d)
        print(f, '->', type(d).__name__, s[:200])
    except Exception as e:
        print(f, 'ERR', e)
