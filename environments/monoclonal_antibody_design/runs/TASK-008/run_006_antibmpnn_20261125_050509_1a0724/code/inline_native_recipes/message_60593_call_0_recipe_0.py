from pathlib import Path
import json
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
SRC=ENV/'src/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
# check for interpreter / environment record
import subprocess
o=subprocess.run(['grep','-rIl','pep_calc.py',str(SRC)],capture_output=True,text=True)
print(o.stdout[:2000])
# check full config for python env
cfg=json.load(open(SRC/'inputs/execution_records/full_config.json'))
s=json.dumps(cfg)
import re
for term in ['python','peptides','mlfold','igdesign','conda']:
    ms=list(re.finditer(term,s,re.I))
    print(term,len(ms), [s[max(0,m.start()-60):m.end()+60].replace('\n',' ') for m in ms[:2]])
