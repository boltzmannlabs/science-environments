import json, hashlib, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
e1 = json.load(open(root/'.execution/e1_evidence.json'))
for ep in e1['endpoints']:
    if ep['id'].startswith('E05'): ep['evidence_path'] = 'runs/EVAL/ev_protenix_scores.csv'
(root/'.execution/e1_evidence.json').write_text(json.dumps(e1))
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for st, f in [('G1.E1_protenix_screening','e1_evidence.json'),('G1.E2_iface_metrics','e2_evidence.json')]:
    r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage',st,'--evidence',str(root/'.execution'/f)],capture_output=True,text=True)
    print(st, r.stdout.strip(), r.stderr.strip()[-200:])