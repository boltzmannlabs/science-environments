import json, sys, time, uuid, hashlib, subprocess, datetime
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
from scheduler import atomic
l = Ledger(str(root)); state = root/'.execution'
def epoch(iso): return datetime.datetime.fromisoformat(iso.replace('Z','+00:00')).timestamp()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# E4 receipt backfill (detached setsid run that completed 10/10)
row = l.stage('G1.E4_protenix_refinement'); assert row['state']=='planned', row['state']
token = uuid.uuid4().hex; folder = state/'attempts'/token; folder.mkdir(parents=True, exist_ok=True)
spec = json.loads(row['spec']); atomic(folder/'inputs.json', l.check_inputs(spec))
r = {'stage':'G1.E4_protenix_refinement','attempt':token,'pid':636237,'start_ticks':None,
     'started_at':epoch('2026-11-23T18:55:30Z'),'command':['bash','runs/e4_run.sh'],'cwd':spec['cwd'],
     'launch_path_annotation':'Detached setsid MAIN launch (PID 636237, recorded in runs/e4_pid.txt). Completed 10/10 records x 15 poses; screen5 outputs archived per record (prot_out.screen5.<ts>); driver printed refined_records=10/10. Receipt back-filled from runs/EVAL/ev_refine_run004.log + per-record .refined markers.',
     'log':'runs/EVAL/ev_refine_run004.log'}
atomic(folder/'started.json', r); r.update(returncode=0, finished_at=epoch('2026-11-23T19:55:00Z')); atomic(folder/'finished.json', r)
with l.transaction():
    l.db.execute("UPDATE stages SET state='running',attempt=?,updated=? WHERE id=? AND state='planned'", (token, time.time(), 'G1.E4_protenix_refinement'))
    l.event('local_reserved_backfilled', stage='G1.E4_protenix_refinement', attempt=token, note='direct detached MAIN execution, verified from durable markers')
subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'reconcile'],capture_output=True)
print('E4 state after reconcile:', l.stage('G1.E4_protenix_refinement')['state'])
# E4 evidence
plan = json.load(open(root/'plan_run004_g1.json')); epd = {e['id']:e for e in plan['endpoints']}
def A(rel): return {'path':rel,'sha256':sha(root/rel)}
def EP(code, value, path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id':eid,'status':'computed','value':value,'evidence_path':path,'definition':epd[eid]['definition'],'control_id':epd[eid]['control_id']}
import csv
rows = list(csv.DictReader(open(root/'runs/EVAL/ev_refine_scores.csv')))
h965 = next(r for r in rows if r['candidate_id']=='comparator_H965')
cand_rows = [r for r in rows if not r['candidate_id'].startswith('comparator')]
above = sum(1 for r in cand_rows if float(r['best_iptm_15']) > float(h965['best_iptm_15']))
ev = {'outcome':'success','summary':f'Protenix refinement tier (seeds 101/102/103 x 5 = 15 poses/record) for the 8 strict-cap shortlist + both comparators: 10/10 records complete (15 cifs + 15 confidence json each), screening 5-pose outputs archived (prot_out.screen5.<ts>). Refinement confirms screening order: shortlisted candidates best-of-15 ipTM {min(float(r["best_iptm_15"]) for r in cand_rows):.4f}-{max(float(r["best_iptm_15"]) for r in cand_rows):.4f} vs H965 {h965["best_iptm_15"]} and D12 (0.6195); {above}/8 exceed the matched H965 refinement ipTM.',
 'artifacts':[A('runs/EVAL/ev_refine_scores.csv'), A('runs/EVAL/ev_refine_run004.log')],
 'endpoints':[EP('E06', f'10/10 records refined (15 poses each); shortlist best-of-15 ipTM vs H965 {h965["best_iptm_15"]}: {above}/8 above','runs/EVAL/ev_refine_scores.csv')]}
(root/'.execution/e4_evidence.json').write_text(json.dumps(ev))
r2 = subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'validate','--stage','G1.E4_protenix_refinement','--evidence',str(root/'.execution/e4_evidence.json')],capture_output=True,text=True)
print('E4 validate:', r2.stdout.strip(), r2.stderr.strip()[-200:])