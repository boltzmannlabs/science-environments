import json, os, re, subprocess, time, uuid
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
st = json.loads(subprocess.run(['python3',L,'--root',str(root),'status'],capture_output=True,text=True).stdout)
for s in st['stages']:
    print(s['id'], s['state'], 'attempt=', s.get('attempt'))
# show scheduler launch section to learn the attempt receipt layout
src = open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/scheduler.py').read()
i = src.find('for row in ledger.ready()'); print(src[i:i+3200])