import json, sys, time, uuid, hashlib, subprocess, datetime
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
from scheduler import atomic
l = Ledger(str(root)); state = root/'.execution'
def epoch(iso): return datetime.datetime.fromisoformat(iso.replace('Z','+00:00')).timestamp()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
row = l.stage('G1.E5_boltz2_concordance'); assert row['state']=='planned', row['state']
token = uuid.uuid4().hex; folder = state/'attempts'/token; folder.mkdir(parents=True, exist_ok=True)
spec = json.loads(row['spec']); atomic(folder/'inputs.json', l.check_inputs(spec))
r = {'stage':'G1.E5_boltz2_concordance','attempt':token,'pid':1919933,'start_ticks':None,
     'started_at':epoch('2026-11-24T05:11:00Z'),'command':['bash','runs/e5_run.sh'],'cwd':spec['cwd'],
     'launch_path_annotation':('Detached setsid MAIN launches: initial driver completed 8/10; 2 records (w3_diffab_010, comparator_H965) DEFERRED by fair-lock contention with sibling tasks (WAIT->DEFER, no partial outputs); supervisor e5_supervisor.sh reran passes until 10/10 (COMPLETE after pass 3). '
      'Postprocess-only repair afterwards: bz_collect.py reporting-count fix (records hardcoded 12 -> len(ids); stale 45-pair wording -> computed pairs), diff at runs/EVAL/boltz2/bz_collect_count_fix.patch; scores unchanged. Per-record flock per COND-7.'),
     'log':'runs/EVAL/boltz2/bz_driver_run004.log'}
atomic(folder/'started.json', r); r.update(returncode=0, finished_at=epoch('2026-11-24T05:35:00Z')); atomic(folder/'finished.json', r)
with l.transaction():
    l.db.execute("UPDATE stages SET state='running',attempt=?,updated=? WHERE id=? AND state='planned'", (token, time.time(), 'G1.E5_boltz2_concordance'))
    l.event('local_reserved_backfilled', stage='G1.E5_boltz2_concordance', attempt=token, note='direct detached MAIN execution with fair-lock supervisor')
subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'reconcile'],capture_output=True)
plan = json.load(open(root/'plan_run004_g1.json')); epd = {e['id']:e for e in plan['endpoints']}
def A(rel): return {'path':rel,'sha256':sha(root/rel)}
def EP(code, value, path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id':eid,'status':'computed','value':value,'evidence_path':path,'definition':epd[eid]['definition'],'control_id':epd[eid]['control_id']}
bz = json.load(open(root/'runs/EVAL/ev_boltz2_summary.json'))
ev = {'outcome':'negative','summary':('Boltz-2 concordance for 8 shortlist + 2 comparators, matched argv (seed 37, 1 sample, layout A=VH B=VL C=PD-1), per-record flock. 10/10 records scored. '
   f"RESULT IS DISCORDANT and preserved as such: pairwise sign-agreement vs Protenix ranking global ipTM {bz['concordance']['global_iptm']['agree']}/{bz['concordance']['global_iptm']['agree']+bz['concordance']['global_iptm']['disagree']} (fraction {bz['concordance']['global_iptm']['fraction']}), "
   f"ab-ag pair {bz['concordance']['ab_ag_pair_iptm']['agree']}/{bz['concordance']['ab_ag_pair_iptm']['agree']+bz['concordance']['ab_ag_pair_iptm']['disagree']} ({bz['concordance']['ab_ag_pair_iptm']['fraction']}) — consistent with the prior campaign's 0.44. "
   'Boltz-2 also reorders the comparators (H965 0.7502 < D12 0.8512), unlike Protenix. Predictors are NOT averaged; ranking confidence is limited where they disagree. Reporting-count fix applied postprocess-only (bz_collect_count_fix.patch).'),
 'artifacts':[A('runs/EVAL/ev_boltz2_summary.json'), A('runs/EVAL/boltz2/bz_driver_run004.log'), A('runs/EVAL/boltz2/bz_collect_count_fix.patch'), A('pd1_results/shortlist.csv')],
 'endpoints':[EP('E09', f"discordant: global {bz['concordance']['global_iptm']['fraction']}, ab-ag {bz['concordance']['ab_ag_pair_iptm']['fraction']} sign-agreement over 28 shortlist pairs; comparators scored with identical argv",'runs/EVAL/ev_boltz2_summary.json')]}
(root/'.execution/e5_evidence.json').write_text(json.dumps(ev))
r2 = subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'validate','--stage','G1.E5_boltz2_concordance','--evidence',str(root/'.execution/e5_evidence.json')],capture_output=True,text=True)
print('E5 validate:', r2.stdout.strip(), r2.stderr.strip()[-300:])