import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/research'
p=R+'/phase1_workflow_portfolio_v1.json'
s=open(p).read()
print('has *** marker:', '***' in s, '| len', len(s))
print('current hash', hashlib.sha256(s.encode()).hexdigest())
d=json.loads(s)
print('parses OK, keys:', len(d))
print('transport_vs_scientific:',json.dumps(d.get('transport_vs_scientific'))[:600])
