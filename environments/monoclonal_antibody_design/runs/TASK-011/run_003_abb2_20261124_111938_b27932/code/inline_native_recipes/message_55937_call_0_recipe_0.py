import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns/evidence_review_task011.json'
d=json.load(open(p))
print('blockers:',json.dumps(d.get('blockers'),indent=1)[:1200])
print('next_action:',d.get('next_action'))
for f in d['findings']:
    if 'scope' in f['finding_id'] or 'verdict' in f['finding_id']:
        print(f['finding_id'],'| severity',f.get('severity'),'|',f['claim'][:220])
