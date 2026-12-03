import json, os, glob
for f in ['/home/boltzmann10/.sci/subagent-runs/sa-0-f7e78cfd.json','/home/boltzmann10/.sci/subagent-runs/sa-0-20c4f8a7.json','/home/boltzmann10/.sci/subagent-runs/sa-0-6edcdf8a.json']:
    d=json.load(open(f)); print(d.get('specialist'),'->',d.get('status'))
print("returns dir:", os.listdir('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns'))
