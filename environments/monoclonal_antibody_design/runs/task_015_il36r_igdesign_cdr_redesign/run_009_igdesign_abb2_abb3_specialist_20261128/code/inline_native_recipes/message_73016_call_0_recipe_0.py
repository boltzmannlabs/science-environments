import json, hashlib
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
ev=json.load(open(PHASE+'/research/ev_EVAL_ABB2.json'))
print('evidence hash',ev['artifacts'][0]['sha256'])
print('current hash  ',hashlib.sha256(open(PHASE+'/results/il36r_results/raw/abb2_alt_scrmsd.json','rb').read()).hexdigest())
# Compare numeric content: reconstruct from earlier printed values is not needed; check native + a few members
d=json.load(open(PHASE+'/results/il36r_results/raw/abb2_alt_scrmsd.json'))
print('native',d['native_control']['scrmsd_A'],'members',len(d['candidates']))
print('predictor',d['predictor'])
