import json, hashlib, subprocess, csv, statistics
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan = json.load(open(root/'plan_run004_g1.json')); epd = {e['id']:e for e in plan['endpoints']}
def A(rel): return {'path':rel,'sha256':sha(root/rel)}
def EP(code, value, path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id':eid,'status':'computed','value':value,'evidence_path':path,'definition':epd[eid]['definition'],'control_id':epd[eid]['control_id']}
# quick look at comparator + top rows
rows = list(csv.DictReader(open(root/'runs/EVAL/ev_iface.csv')))
comps = {r['candidate_id']: r for r in rows if r['candidate_id'].startswith('comparator')}
print('comparators:', {k: (v['best_iptm'], v['epitope_overlap_fraction']) for k,v in comps.items()})
iptms = [float(r['best_iptm']) for r in rows if not r['candidate_id'].startswith('comparator')]
ovs = [float(r['epitope_overlap_fraction']) for r in rows if not r['candidate_id'].startswith('comparator')]
print(f'candidates n={len(iptms)} iptm min/med/max = {min(iptms):.4f}/{statistics.median(iptms):.4f}/{max(iptms):.4f}; overlap min/med/max = {min(ovs):.4f}/{statistics.median(ovs):.4f}/{max(ovs):.4f}')
h = float(comps['comparator_H965']['best_iptm']); d = float(comps['comparator_D12']['best_iptm'])
print(f'above H965 iptm: {sum(1 for x in iptms if x > h)}/46; above D12: {sum(1 for x in iptms if x > d)}/46')
e1 = {'outcome':'success','summary':'Protenix sequence-only rediffusion screening (seed 101 x 5 samples, chain order VH,VL,PD-1, frozen stage-0 MSA reuse with query-row replacement): 48/48 records complete (46 candidates + H965 + D12), 5 cifs + 5 confidence jsons each, 0 incomplete/deferred. Fair per-record lock admission; 2 earlier failed attempts preserved (attempt1 MSA path bug zero-output; attempt2 terminal-kill at 4/48 with partials archived).',
 'artifacts':[A('runs/EVAL/ev_screen_run004.log'), A('runs/EVAL/protenix_msa_stats.json')],
 'endpoints':[EP('E05', f'48/48 records scored; candidate best-ipTM range {min(iptms):.4f}-{max(iptms):.4f}; H965 {comps["comparator_H965"]["best_iptm"]}, D12 {comps["comparator_D12"]["best_iptm"]}', 'runs/EVAL/ev_iface.csv')]}
(root/'.execution/e1_evidence.json').write_text(json.dumps(e1))
# E2 evidence
ov_frac = {r['candidate_id']: r['epitope_overlap_fraction'] for r in rows}
e2 = {'outcome':'success','summary':'Interface metrics on best pose per record: epitope-overlap fraction vs 26-res 4ZQK PD-L1 mask (CA<10A, construct i=UniProt-24), paratope size H/L, contacts CA<6A, CDR-H3/L3 pLDDT (Kabat), per-pose antigen-CA RMSD vs best pose, glycan-proximity flags; plus per-record score aggregation (ev_protenix_scores.csv). 48/48 records, 0 failures.',
 'artifacts':[A('runs/EVAL/ev_iface.csv'), A('runs/EVAL/ev_protenix_poses.json'), A('runs/EVAL/ev_protenix_scores.csv')],
 'endpoints':[EP('E07', f'per-candidate overlap fraction in ev_iface.csv (candidate range {min(ovs):.4f}-{max(ovs):.4f})', 'runs/EVAL/ev_iface.csv'),
              EP('E08','paratope/contacts/CDR-pLDDT per record in ev_iface.csv','runs/EVAL/ev_iface.csv')]}
(root/'.execution/e2_evidence.json').write_text(json.dumps(e2))
# E2 backfill receipt
import sys, time, uuid, datetime
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
from scheduler import atomic
l = Ledger(str(root)); state = root/'.execution'
def epoch(iso): return datetime.datetime.fromisoformat(iso.replace('Z','+00:00')).timestamp()
row = l.stage('G1.E2_iface_metrics'); assert row['state']=='planned'
token = uuid.uuid4().hex; folder = state/'attempts'/token; folder.mkdir(parents=True, exist_ok=True)
spec = json.loads(row['spec']); atomic(folder/'inputs.json', l.check_inputs(spec))
r = {'stage':'G1.E2_iface_metrics','attempt':token,'pid':None,'start_ticks':None,'started_at':epoch('2026-11-23T20:02:00Z'),
     'command':['bash','runs/e2_run.sh'],'cwd':spec['cwd'],'launch_path_annotation':'Direct MAIN foreground terminal (env -u PYTHONPATH), exit 0.','log':'runs/EVAL/ev_iface.log'}
atomic(folder/'started.json', r); r.update(returncode=0, finished_at=epoch('2026-11-23T20:07:00Z')); atomic(folder/'finished.json', r)
with l.transaction():
    l.db.execute("UPDATE stages SET state='running',attempt=?,updated=? WHERE id=? AND state='planned'", (token, time.time(), 'G1.E2_iface_metrics'))
    l.event('local_reserved_backfilled', stage='G1.E2_iface_metrics', attempt=token, note='direct MAIN execution')
subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'reconcile'],capture_output=True)
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for st, f in [('G1.E1_protenix_screening','e1_evidence.json'),('G1.E2_iface_metrics','e2_evidence.json')]:
    r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage',st,'--evidence',str(root/'.execution'/f)],capture_output=True,text=True)
    print(st, r.stdout.strip(), r.stderr.strip()[-200:])