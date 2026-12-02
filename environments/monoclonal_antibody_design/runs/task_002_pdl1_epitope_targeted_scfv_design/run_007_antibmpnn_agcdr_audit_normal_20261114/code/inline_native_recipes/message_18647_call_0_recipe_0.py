import json
cands = json.load(open('agcdr1_eval_candidates.json'))
# print submission payloads as JSON for exact transfer
for c in cands[:4]:
    print(json.dumps({'Protein_Sequences': [c['antigen'], c['scfv']], 'experiment_name': f"task002_agcdr1_cand{c['idx']}_eval"}))
