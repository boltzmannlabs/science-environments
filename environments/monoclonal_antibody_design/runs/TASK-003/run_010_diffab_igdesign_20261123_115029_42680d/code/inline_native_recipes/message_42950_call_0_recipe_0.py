import subprocess, json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
# point w3_collect at the relocated raw dir and re-run (CPU parse of unchanged PDBs)
p = root/'runs/W3/w3_collect_run004.py'
s = p.read_text()
s = s.replace('runs/out_h3l3_n32") / "w3_h3l3_codesign_h3l3"', 'runs/out_h3l3_n32_raw") / "w3_h3l3_codesign_h3l3"')
p.write_text(s)
print('patched OUTROOT to raw dir')
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r = subprocess.run(['bash','-c',f'cd {root}/runs/W3 && /home/boltzmann10/anaconda3/envs/diffab/bin/python w3_collect_run004.py > logs/w3_collect.log 2>&1 && mv w3_candidates.fasta w3_cdr_table.csv w3_collect.json outputs/'],capture_output=True,text=True)
print('w3 collect rerun:', r.returncode, r.stderr[-200:])
import json
print(json.load(open(root/'runs/W3/outputs/w3_collect.json'))['counts'])
print(json.load(open(root/'runs/W3/outputs/w3_collect.json'))['framework_check'])