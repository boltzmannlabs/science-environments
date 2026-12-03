import json, csv, hashlib, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan = json.load(open(root/'plan_run004_g1.json'))
epd = {e['id']: e for e in plan['endpoints']}
def A(rel): return {'path': rel, 'sha256': sha(root/rel)}
def EP(code, value, evidence_path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id': eid, 'status': 'computed', 'value': value, 'evidence_path': evidence_path,
            'definition': epd[eid]['definition'], 'control_id': epd[eid]['control_id']}
rows = list(csv.DictReader(open(root/'runs/EVAL/ev_gateseq.csv')))
n_fr = sum(1 for r in rows if r['fr_identity_pass']=='True')
n_anam = sum(1 for r in rows if r['anarci_match_arithmetic']=='True')
c1 = {'outcome':'success',
 'summary':f'Collected 62 unique paired candidates (30 IgDesign + 32 DiffAb); ANARCI kabat+chothia on 64 records (all H/K). Gates: 55/62 pass, 7 fail (DiffAb N-glycosylation motif hard-fail). FR identity {n_fr}/64 (comparators included); ANARCI-vs-arithmetic agreement {n_anam}/64. Lane-balanced cap 46 -> pool 48 records (W2=25, W3=21) + comparators.',
 'artifacts':[A('runs/EVAL/ev_manifest.json'), A('runs/EVAL/ev_gateseq.csv'), A('runs/EVAL/ev_eval_pool.json'), A('runs/EVAL/anarci/anarci_results.json')],
 'endpoints':[
   EP('E01', f'{n_fr}/64 records FR byte-identical to Table 1 framework', 'runs/EVAL/ev_gateseq.csv'),
   EP('E02', '62/62 paired VH/VL; CDR-H3 lengths within 7-18 and CDR-L3 within 9-11; CDR1/2 at germline lengths', 'runs/EVAL/ev_gateseq.csv'),
   EP('E03', f'{n_anam}/64 ANARCI kabat+chothia chain-type H/K with CDR calls matching segment arithmetic', 'runs/EVAL/anarci/anarci_results.json'),
   EP('E04', '55/62 candidates pass liability gates; 7 DiffAb hard-fails on N-glyc NX(S/T) motif; comparators scanned not gated', 'runs/EVAL/ev_gateseq.csv'),
 ]}
(root/'.execution/c1_evidence.json').write_text(json.dumps(c1))
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for st, f in [('G1.D1_diffab_arm','d1_evidence.json'),('G1.D2_igdesign_arm','d2_evidence.json'),('G1.C1_collect_dedup_gates','c1_evidence.json')]:
    r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage',st,'--evidence',str(root/'.execution'/f)],capture_output=True,text=True)
    print(st, r.stdout.strip(), r.stderr.strip()[-200:])