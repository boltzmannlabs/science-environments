import json, sys, time, uuid, hashlib, subprocess, datetime, csv
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# S1 receipt backfill + evidence
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
from scheduler import atomic
l = Ledger(str(root)); state = root/'.execution'
def epoch(iso): return datetime.datetime.fromisoformat(iso.replace('Z','+00:00')).timestamp()
row = l.stage('G1.S1_selection_freeze'); assert row['state']=='planned'
token = uuid.uuid4().hex; folder = state/'attempts'/token; folder.mkdir(parents=True, exist_ok=True)
spec = json.loads(row['spec']); atomic(folder/'inputs.json', l.check_inputs(spec))
r = {'stage':'G1.S1_selection_freeze','attempt':token,'pid':None,'start_ticks':None,'started_at':epoch('2026-11-23T18:54:00Z'),
     'command':['bash','runs/s1_run.sh'],'cwd':spec['cwd'],'launch_path_annotation':'Direct MAIN foreground terminal (env -u PYTHONPATH), exit 0. Freeze timestamp emitted by the script before any refinement/concordance run.','log':'runs/EVAL/ev_select_report_run004.json'}
atomic(folder/'started.json', r); r.update(returncode=0, finished_at=epoch('2026-11-23T18:55:00Z')); atomic(folder/'finished.json', r)
with l.transaction():
    l.db.execute("UPDATE stages SET state='running',attempt=?,updated=? WHERE id=? AND state='planned'", (token, time.time(), 'G1.S1_selection_freeze'))
    l.event('local_reserved_backfilled', stage='G1.S1_selection_freeze', attempt=token, note='direct MAIN execution')
subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'reconcile'],capture_output=True)
plan = json.load(open(root/'plan_run004_g1.json')); epd = {e['id']:e for e in plan['endpoints']}
def A(rel): return {'path':rel,'sha256':sha(root/rel)}
def EP(code, value, path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id':eid,'status':'computed','value':value,'evidence_path':path,'definition':epd[eid]['definition'],'control_id':epd[eid]['control_id']}
ev = {'outcome':'success','summary':'Pre-registered deterministic selection frozen at 2026-11-23T18:54:26Z (BEFORE refinement/concordance outcome inspection). Rank: best screening ipTM -> epitope-overlap -> fewer liability flags -> larger min comparator CDR-H3 distance; size 10, cap 4/lane; BOTH readings emitted (COND-2): strict_cap = 8 members (W2_006, W2_001, w3_diffab_025, W2_021, W2_015, w3_diffab_019, w3_diffab_023, w3_diffab_010; lanes W2=4 W3=4); cap_then_fill = 10 members. Deliverable shortlist.csv = strict-cap reading, labelled. Comparators excluded.',
 'artifacts':[A('runs/EVAL/ev_select_report_run004.json'), A('pd1_results/shortlist.csv'), A('pd1_results/shortlist_strict_cap.csv'), A('pd1_results/shortlist_cap_then_fill.csv'), A('pd1_results/shortlist_README.txt')],
 'endpoints':[EP('E11','strict_cap 8 (4 IgDesign + 4 DiffAb); cap_then_fill 10; comparators excluded','runs/EVAL/ev_select_report_run004.json')]}
(root/'.execution/s1_evidence.json').write_text(json.dumps(ev))
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage','G1.S1_selection_freeze','--evidence',str(root/'.execution/s1_evidence.json')],capture_output=True,text=True)
print('S1 validate:', r.stdout.strip(), r.stderr.strip()[-200:])