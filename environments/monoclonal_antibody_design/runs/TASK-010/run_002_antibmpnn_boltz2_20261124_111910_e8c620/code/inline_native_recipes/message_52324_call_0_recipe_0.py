import json, shutil, os, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
p=R+'/.execution/w2s0_replacement.json'
d=json.load(open(p))
os.makedirs(R+'/runs_w2/qual_v2', exist_ok=True)
shutil.copy(R+'/runs_w2/qualification_report.json', R+'/runs_w2/qual_v2/qualification_report.json')
d['outputs'][0]['path']='runs_w2/qual_v2/qualification_report.json'
json.dump(d, open(p,'w'), indent=2)
print('s0 paths:', [o['path'] for o in d['outputs']])
