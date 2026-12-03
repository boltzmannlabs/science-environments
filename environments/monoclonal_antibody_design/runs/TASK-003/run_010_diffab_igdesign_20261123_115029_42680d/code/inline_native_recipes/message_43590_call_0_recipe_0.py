import json, hashlib, subprocess, shutil
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
shutil.copyfile(root/'runs/EVAL/ev_boltz2_summary.json', root/'runs/EVAL/boltz2/bz_summary_run004.json')
ev = json.load(open(root/'.execution/e5_evidence.json'))
ev['artifacts'].insert(0, {'path':'runs/EVAL/boltz2/bz_summary_run004.json','sha256':sha(root/'runs/EVAL/boltz2/bz_summary_run004.json')})
ev['summary'] += ' Declared output slot runs/EVAL/boltz2/bz_summary_run004.json holds a byte-identical copy of ev_boltz2_summary.json.'
(root/'.execution/e5_evidence.json').write_text(json.dumps(ev))
for ep in ev['endpoints']:
    if ep['id'].startswith('E09'): ep['evidence_path'] = 'runs/EVAL/boltz2/bz_summary_run004.json'
(root/'.execution/e5_evidence.json').write_text(json.dumps(ev))
r2 = subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'validate','--stage','G1.E5_boltz2_concordance','--evidence',str(root/'.execution/e5_evidence.json')],capture_output=True,text=True)
print('E5 validate:', r2.stdout.strip(), r2.stderr.strip()[-200:])