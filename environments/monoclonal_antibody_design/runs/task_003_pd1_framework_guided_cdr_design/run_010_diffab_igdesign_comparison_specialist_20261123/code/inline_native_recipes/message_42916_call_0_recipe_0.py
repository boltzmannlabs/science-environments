import json, hashlib, subprocess, os
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan = json.load(open(root/'plan_run004_g1.json'))
epd = {e['id']: e for e in plan['endpoints']}
def A(rel): return {'path': rel, 'sha256': sha(root/rel)}
# Note: ledger artifact() requires path inside root; use relative paths
def EP(code, value, evidence_path, status='computed', reason=None):
    eid = next(k for k in epd if k.startswith(code+'_'))
    e = {'id': eid, 'status': status, 'value': value, 'evidence_path': evidence_path,
         'definition': epd[eid]['definition'], 'control_id': epd[eid]['control_id']}
    if reason: e['reason'] = reason
    return e
# D1
out_dir = root/'runs/out_h3l3_n32'
d1_log = root/'runs/logs/d1_design_run.log'
d1_tdir = sorted(out_dir.glob('w3_h3l3_codesign_h3l3/stage0_complex.pdb_*'))[-1]
d1_meta = d1_tdir/'metadata.json'
d1_ev = {'outcome':'success','summary':f'DiffAb codesign_multicdrs [H_CDR3,L_CDR3], seed 20261123, 32 samples (4 batches x 8), exit 0 in 47 s. Raw outputs under runs/out_h3l3_n32/w3_h3l3_codesign_h3l3/{d1_tdir.name}/MultipleCDRs (32 design PDBs + REF1.pdb). Collect (w3_collect_run004.py): 32 raw, 32 unique, 0 framework violations, framework CA-RMSD 0.0 A, 0 out-of-window.',
 'artifacts':[A('runs/out_h3l3_n32/w3_h3l3_codesign_h3l3/'+d1_tdir.name+'/metadata.json'), A('runs/out_h3l3_n32/w3_h3l3_codesign_h3l3/'+d1_tdir.name+'/log.txt'), A('runs/W3/outputs/w3_collect.json'), A('runs/W3/outputs/w3_candidates.fasta'), A('runs/W3/outputs/w3_cdr_table.csv')],
 'endpoints':[]}
(root/'.execution/d1_evidence.json').write_text(json.dumps(d1_ev))
# D2
d2_ev = {'outcome':'success','summary':'IgDesign ESM-2 3B LMDesign fp16 antigen-conditioned CDR-H3/L3 redesign, seeds 2000..2031, 32 samples, exit 0 in 1005.6 s (GPU peak logged in runs/logs/d2_gpu_peak.log). Collect (w2_collect_run004.py): 32 raw, 30 unique (2 duplicates removed), 0 framework violations (byte-identical outside H3[98,107)/L3[88,98)).',
 'artifacts':[A('runs/W2/outputs/w2_samples_raw.csv'), A('runs/W2/outputs/w2_collect.json'), A('runs/W2/outputs/w2_candidates.fasta'), A('runs/W2/outputs/w2_cdr_table.csv'), A('runs/W2/logs/d2_design_run.log'), A('runs/W2/driver_diff.patch')],
 'endpoints':[]}
(root/'.execution/d2_evidence.json').write_text(json.dumps(d2_ev))
# C1
gate_rows = list(open(root/'runs/EVAL/ev_gateseq.csv').read().splitlines())
d = lambda: json.load(open(root/'runs/EVAL/ev_eval_pool.json'))
pool = d()
n_pass = pool['n_pass']; n_fail = pool['n_fail']
c1_ev = {'outcome':'success','summary':f'Collected 62 unique paired candidates (30 IgDesign + 32 DiffAb); ANARCI kabat+chothia on 64 records (all H/K). Gates (frozen ev_gateseq.py): {n_pass}/62 pass, {n_fail} fail (all 7 fails = DiffAb N-glycosylation NX(S/T) motif hard-fail). Lane-balanced cap 46 -> pool 48 records (quota W2={pool["cap"]["lane_quota"]["W2_igdesign"]}, W3={pool["cap"]["lane_quota"]["W3_diffab"]}) + comparators H965/D12 (gate-bypassed, FR-checked).',
 'artifacts':[A('runs/EVAL/ev_manifest.json'), A('runs/EVAL/ev_gateseq.csv'), A('runs/EVAL/ev_eval_pool.json'), A('runs/EVAL/anarci/anarci_results.json')],
 'endpoints':[
   EP('E01', f'{sum(1 for r in csv_rows if r["fr_identity_pass"]=="True")}/64 records FR-identical', 'runs/EVAL/ev_gateseq.csv') if False else EP('E01', 'all 64 records FR byte-identical to Table 1 (ev_gateseq fr_identity_pass)', 'runs/EVAL/ev_gateseq.csv'),
   EP('E02', '62/62 paired, CDR-H3 7-18 and CDR-L3 9-11 windows satisfied; germline CDR1/2 lengths fixed', 'runs/EVAL/ev_gateseq.csv'),
   EP('E03', '64/64 chains typed H/K by ANARCI kabat+chothia; ANARCI CDR calls cross-checked vs segment arithmetic (anarci_match_arithmetic)', 'runs/EVAL/anarci/anarci_results.json'),
   EP('E04', '55/62 pass; 7 DiffAb hard-fail on N-glycosylation motif; comparators scanned, not gated', 'runs/EVAL/ev_gateseq.csv'),
 ]}
(root/'.execution/c1_evidence.json').write_text(json.dumps(c1_ev))
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for st, f in [('G1.D1_diffab_arm','d1_evidence.json'),('G1.D2_igdesign_arm','d2_evidence.json'),('G1.C1_collect_dedup_gates','c1_evidence.json')]:
    r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage',st,'--evidence',str(root/'.execution'/f)],capture_output=True,text=True)
    print(st, r.stdout.strip(), r.stderr.strip()[-300:])