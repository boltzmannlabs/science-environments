import json, sys, time, uuid, hashlib, subprocess, datetime
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger, canonical
from scheduler import atomic
l = Ledger(str(root)); state = root/'.execution'
def epoch(iso): return datetime.datetime.fromisoformat(iso.replace('Z','+00:00')).timestamp()
def backfill(stage, started, finished, cmd, log, note, rc=0):
    row = l.stage(stage); assert row['state']=='planned', (stage,row['state'])
    token = uuid.uuid4().hex; folder = state/'attempts'/token; folder.mkdir(parents=True, exist_ok=True)
    spec = json.loads(row['spec']); atomic(folder/'inputs.json', l.check_inputs(spec))
    r = {'stage':stage,'attempt':token,'pid':None,'start_ticks':None,'started_at':epoch(started),'command':cmd,'cwd':spec['cwd'],'launch_path_annotation':note,'log':log}
    atomic(folder/'started.json', r); r.update(returncode=rc, finished_at=epoch(finished)); atomic(folder/'finished.json', r)
    with l.transaction():
        l.db.execute("UPDATE stages SET state='running',attempt=?,updated=? WHERE id=? AND state='planned'", (token, time.time(), stage))
        l.event('local_reserved_backfilled', stage=stage, attempt=token, note='receipt back-fill for direct MAIN execution')
    return token
backfill('G1.E3_seqmetrics','2026-11-23T17:35:00Z','2026-11-23T17:35:20Z',['bash','runs/e3_run.sh'],'runs/EVAL/ev_seqmetrics.log',
         'Direct MAIN foreground terminal (env -u PYTHONPATH -u PYTHONHOME), exit 0, E3_DONE. Receipt back-filled from log.')
subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'reconcile'],capture_output=True)
plan = json.load(open(root/'plan_run004_g1.json')); epd = {e['id']:e for e in plan['endpoints']}
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def EP(code, value, path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id':eid,'status':'computed','value':value,'evidence_path':path,'definition':epd[eid]['definition'],'control_id':epd[eid]['control_id']}
ev = {'outcome':'success','summary':'Comparator-distance metrics for 46 pooled candidates: CDR-H3/L3 Levenshtein edit distance and length diff vs H965 and D12, FR identity % vs both, near-duplicate flag (<3 H3 edits). 0 near-duplicates. ANARCI-vs-gateseq CDR window cross-check passed for both comparators. D12 VL is IGKV1-39 (noted).',
      'artifacts':[{'path':'runs/EVAL/ev_seqmetrics.csv','sha256':sha(root/'runs/EVAL/ev_seqmetrics.csv')}],
      'endpoints':[EP('E10','46 candidates: h3_min_editdist >= 3 for all (0 near-duplicates); per-candidate distances in ev_seqmetrics.csv','runs/EVAL/ev_seqmetrics.csv')]}
(root/'.execution/e3_evidence.json').write_text(json.dumps(ev))
r = subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'validate','--stage','G1.E3_seqmetrics','--evidence',str(root/'.execution/e3_evidence.json')],capture_output=True,text=True)
print('E3 validate:', r.stdout.strip(), r.stderr.strip()[-200:])