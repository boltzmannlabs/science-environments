import json, hashlib, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
REC=R+'/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Gather key input hashes
paths={
 'task':'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_011_il17a_igdesign_cdr_redesign.md',
 'benchmark':'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_011_il17a_igdesign_cdr_redesign/reference.md',
 'csv':R+'/inputs/Afasevikumab-IL17A.csv',
 '6ppg':R+'/inputs/6ppg.pdb',
 'native_cdrs':R+'/inputs/native_cdrs.json',
 'old_metrics':R+'/results/raw/boltz2_metrics.json',
}
for k,p in paths.items(): print(k,sha(p))
