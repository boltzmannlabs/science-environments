import json, os
raw = json.load(open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_003_pd1_framework_guided_cdr_design/runs/run_001/metrics_raw.json'))
b2 = raw['boltz2']
todo = []
done = [('cand_rank2','PD1:VH')]
for tag in ['H965_control','cand_rank1','cand_rank2','cand_rank3','cand_rank4','cand_rank5']:
    for pair, m in b2[tag].items():
        if 'pdb' in m and (tag, pair) not in done:
            todo.append((tag, pair, m['pdb']))
for t in todo: print(t)
