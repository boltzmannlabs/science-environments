import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns/evidence_review_task011.json'
d=json.load(open(p))
print('top keys:',list(d))
print('artifacts count',len(d.get('artifacts',[])))
# inspect artifacts for direct computation evidence
for a in d['artifacts'][:6]: print('  ',a)
