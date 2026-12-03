import json, hashlib, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
e1 = json.load(open(root/'.execution/e1_evidence.json'))
e1['artifacts'] += [{'path':'runs/EVAL/ev_protenix_scores.csv','sha256':sha(root/'runs/EVAL/ev_protenix_scores.csv')},
                    {'path':'runs/EVAL/ev_protenix_poses.json','sha256':sha(root/'runs/EVAL/ev_protenix_poses.json')}]
e1['summary'] += ' (ev_protenix_scores.csv and ev_protenix_poses.json are the declared E1 output slots; parsed by ev_iface/ev_scores in the E2 step against these same pose files.)'
(root/'.execution/e1_evidence.json').write_text(json.dumps(e1))
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for st, f in [('G1.E1_protenix_screening','e1_evidence.json'),('G1.E2_iface_metrics','e2_evidence.json')]:
    r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage',st,'--evidence',str(root/'.execution'/f)],capture_output=True,text=True)
    print(st, r.stdout.strip(), r.stderr.strip()[-200:])