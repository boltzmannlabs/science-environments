import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/research'
d=json.load(open(R+'/phase1_independent_evidence_review_v1.json'))
print('keys',list(d))
for f in d.get('findings',[]):
    print('---',f.get('finding_id'),'| severity',f.get('severity'),'|',f.get('claim','')[:250])
    print('    next:',str(f.get('next_action',''))[:200])
