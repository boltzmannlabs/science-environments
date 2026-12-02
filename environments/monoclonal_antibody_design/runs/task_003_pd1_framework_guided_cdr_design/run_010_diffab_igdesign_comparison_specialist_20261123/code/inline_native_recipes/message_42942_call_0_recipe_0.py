import json, sys, time, uuid, hashlib
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger, canonical
from scheduler import atomic
l = Ledger(str(root))
state = root/'.execution'

BACKFILL = {
 'G1.D1_diffab_arm': {'pid': 302253, 'started_at': '2026-11-23T16:34:30Z', 'finished_at': '2026-11-23T16:36:10Z',
   'log': 'runs/d1_wrapper.log', 'cmd': ['bash','runs/d1_run.sh'],
   'note': 'Attempt 1 (proc_94f5629f303a) failed on a config-path bug with zero output; driver path constant fixed (runs/d1_wrapper.attempt1_pathbug.log retained); this receipt records attempt 2 (proc_21e931217ca6, exit 0, 32/32 designs). Launch path: direct MAIN terminal background; receipt back-filled from wrapper log + terminal process handle, not runner.py.'},
 'G1.D2_igdesign_arm': {'pid': 306168, 'started_at': '2026-11-23T16:36:30Z', 'finished_at': '2026-11-23T16:53:15Z',
   'log': 'runs/d2_wrapper.log', 'cmd': ['bash','runs/d2_run.sh'],
   'note': 'Launch path: direct MAIN terminal background (proc_262615d67e68, exit 0, 32 samples, DONE 1005.6s per runs/W2/logs/d2_design_run.log). Receipt back-filled from wrapper log + terminal process handle, not runner.py.'},
 'G1.C1_collect_dedup_gates': {'pid': None, 'started_at': '2026-11-23T16:54:00Z', 'finished_at': '2026-11-23T16:56:30Z',
   'log': 'runs/EVAL/ev_prep.log + ev_gateseq.log', 'cmd': ['bash','runs/c1_run.sh'],
   'note': 'Launch path: direct MAIN foreground terminal call (c1_run.sh printed C1_DONE, exit 0). Receipt back-filled from logs; no separate wrapper pid.'},
}
import datetime
def epoch(iso): return datetime.datetime.fromisoformat(iso.replace('Z','+00:00')).timestamp()
for stage, info in BACKFILL.items():
    row = l.stage(stage)
    assert row['state'] == 'planned', (stage, row['state'])
    token = uuid.uuid4().hex
    folder = state/'attempts'/token; folder.mkdir(parents=True, exist_ok=True)
    spec = json.loads(row['spec'])
    resolved = l.check_inputs(spec)
    atomic(folder/'inputs.json', resolved)
    receipt = {'stage': stage, 'attempt': token, 'pid': info['pid'], 'start_ticks': None,
               'started_at': epoch(info['started_at']), 'command': info['cmd'], 'cwd': spec['cwd'],
               'launch_path_annotation': info['note'], 'log': info['log']}
    atomic(folder/'started.json', receipt)
    receipt.update(returncode=0, finished_at=epoch(info['finished_at']))
    atomic(folder/'finished.json', receipt)
    with l.transaction():
        l.db.execute("UPDATE stages SET state='running',attempt=?,updated=? WHERE id=? AND state='planned'",
                     (token, time.time(), stage))
        l.event('local_reserved_backfilled', stage=stage, attempt=token, note='receipt back-fill for direct MAIN execution')
    print(stage, 'attempt', token[:12], 'receipts written')
# reconcile via CLI
import subprocess
r = subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'reconcile'],capture_output=True,text=True)
print('reconcile:', r.stdout.strip()[:400], r.stderr.strip()[:200])
r = subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'status'],capture_output=True,text=True)
st = json.loads(r.stdout)
for s in st['stages']: print(s['id'], s['state'])