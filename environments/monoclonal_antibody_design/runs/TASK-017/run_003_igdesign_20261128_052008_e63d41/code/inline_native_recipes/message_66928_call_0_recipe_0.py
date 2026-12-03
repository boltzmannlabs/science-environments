import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
for sid,res in [('GEN_HCDR3_manual','runs/hcdr3_only/results_manual.csv'),('GEN_HCDR123_manual','runs/hcdr123/results_manual.csv')]:
    p=root+f'/research/evidence_{sid}.json'; ev=json.load(open(p))
    for e in ev['endpoints']: e['evidence_path']=res
    write_file(p,json.dumps(ev,indent=2)+'\n')
    print('fixed',sid)
