import json, hashlib, shutil
D='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns'
p=D+'/evidence_review_task011.json'
d=json.load(open(p))
print('phase',d['phase'])
# Create a research-phase analog that preserves the same evidence-review as a research return too
r=dict(d); r['phase']='research'; r['run_id']=d['run_id']+'-research'
json.dump(r,open(D+'/evidence_review_task011_research.json','w'),indent=2)
print('written', hashlib.sha256(open(D+'/evidence_review_task011_research.json','rb').read()).hexdigest())
