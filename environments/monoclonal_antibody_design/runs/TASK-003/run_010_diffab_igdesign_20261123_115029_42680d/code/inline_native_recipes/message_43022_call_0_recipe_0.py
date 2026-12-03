import json, sys, time, uuid, hashlib, subprocess, datetime, csv
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
from scheduler import atomic
l = Ledger(str(root)); state = root/'.execution'
def epoch(iso): return datetime.datetime.fromisoformat(iso.replace('Z','+00:00')).timestamp()
row = l.stage('G1.E1_protenix_screening'); assert row['state']=='planned'
token = uuid.uuid4().hex; folder = state/'attempts'/token; folder.mkdir(parents=True, exist_ok=True)
spec = json.loads(row['spec']); atomic(folder/'inputs.json', l.check_inputs(spec))
r = {'stage':'G1.E1_protenix_screening','attempt':token,'pid':389021,'start_ticks':None,'started_at':epoch('2026-11-23T17:19:00Z'),
     'command':['bash','runs/e1_run.sh'],'cwd':spec['cwd'],
     'launch_path_annotation':'Detached setsid MAIN launch (PID 389021) after two earlier attempts: attempt1 failed on MSA path (zero GPU work), attempt2 killed by terminal timeout at 4/48 (partials archived prot_out.partial.*). Resumed via driver SKIP logic; finished 48/48. Receipt back-filled from runs/EVAL/ev_screen_run004.log.',
     'log':'runs/EVAL/ev_screen_run004.log'}
atomic(folder/'started.json', r); r.update(returncode=0, finished_at=epoch('2026-11-23T19:58:00Z')); atomic(folder/'finished.json', r)
with l.transaction():
    l.db.execute("UPDATE stages SET state='running',attempt=?,updated=? WHERE id=? AND state='planned'", (token, time.time(), 'G1.E1_protenix_screening'))
    l.event('local_reserved_backfilled', stage='G1.E1_protenix_screening', attempt=token, note='direct detached MAIN execution')
subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'reconcile'],capture_output=True)
print('E1 reconciled ->', l.stage('G1.E1_protenix_screening')['state'])