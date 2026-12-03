import json, csv
d = json.load(open('candidate_eval_scores_v2.json'))
print(json.dumps(d['candidates'][0], indent=1))
print('n candidates:', len(d['candidates']))
rows = json.load(open('agcdr1_eval_scores_final.json'))
print(json.dumps(rows[0], indent=1))
ec = json.load(open('eval_candidates.json'))
print('eval_candidates keys:', list(ec[0].keys()))
