import json, hashlib, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def A(rel): return {'path':rel,'sha256':sha(root/rel)}
tdir = sorted((root/'runs/out_h3l3_n32_raw/w3_h3l3_codesign_h3l3').glob('stage0_complex.pdb_*'))[-1]
rel_t = str(tdir.relative_to(root))
d1 = {'outcome':'success',
 'summary':('DiffAb codesign_multicdrs [H_CDR3,L_CDR3], seed 20261123, 32 samples (4 batches x 8), exit 0 in 47 s. Raw outputs relocated intact to runs/out_h3l3_n32_raw (37 files hashed in the declared output runs/out_h3l3_n32 manifest). '
  'Collect (w3_collect_run004.py, rerun against relocated dir under clean env; sequences byte-identical to first parse): 32 raw, 32 unique, 0 framework violations, framework CA-RMSD 0.0 A, 0 out-of-window.'),
 'artifacts':[A('runs/out_h3l3_n32'), A(rel_t+'/metadata.json'), A(rel_t+'/log.txt'), A('runs/W3/outputs/w3_collect.json'), A('runs/W3/outputs/w3_candidates.fasta'), A('runs/W3/outputs/w3_cdr_table.csv'), A('runs/logs/d1_design_run.log'), A('runs/d1_wrapper.log')],
 'endpoints':[]}
(root/'.execution/d1_evidence.json').write_text(json.dumps(d1))
c1 = json.load(open(root/'.execution/c1_evidence.json'))
c1['artifacts'] = [A('runs/EVAL/ev_manifest.json'), A('runs/EVAL/ev_gateseq.csv'), A('runs/EVAL/ev_eval_pool.json'), A('runs/EVAL/anarci/anarci_results.json')]
(root/'.execution/c1_evidence.json').write_text(json.dumps(c1))
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for st, f in [('G1.D1_diffab_arm','d1_evidence.json'),('G1.C1_collect_dedup_gates','c1_evidence.json')]:
    r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage',st,'--evidence',str(root/'.execution'/f)],capture_output=True,text=True)
    print(st, r.stdout.strip(), r.stderr.strip()[-300:])