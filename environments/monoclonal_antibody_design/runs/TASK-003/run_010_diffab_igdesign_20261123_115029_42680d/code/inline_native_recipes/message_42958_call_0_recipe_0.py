import json, hashlib, subprocess, shutil
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# adopt rerun outputs (correct relocated paths)
for f in ['w3_candidates.fasta','w3_cdr_table.csv','w3_collect.json']:
    shutil.copyfile(Path('/tmp/w3_rerun')/f, root/'runs/W3/outputs'/f)
ev = json.load(open(root/'.execution/d1_evidence.json'))
ev['artifacts'] = [
  {'path':'runs/out_h3l3_n32','sha256':sha(root/'runs/out_h3l3_n32')},
] + [{'path':a['path'],'sha256':sha(root/a['path'])} for a in ev['artifacts'] if 'OUT_MANIFEST' not in a['path']]
ev['summary'] = ('DiffAb codesign_multicdrs [H_CDR3,L_CDR3], seed 20261123, 32 samples (4 batches x 8), exit 0 in 47 s. Raw outputs relocated intact to runs/out_h3l3_n32_raw (37 files hashed in the declared output runs/out_h3l3_n32 manifest). '
  'Collect (w3_collect_run004.py, rerun against relocated dir under clean env; sequences byte-identical to first parse): 32 raw, 32 unique, 0 framework violations, framework CA-RMSD 0.0 A, 0 out-of-window.')
(root/'.execution/d1_evidence.json').write_text(json.dumps(ev))
c1 = json.load(open(root/'.execution/c1_evidence.json'))
c1['artifacts'] = [{'path':a['path'],'sha256':sha(root/a['path'])} for a in c1['artifacts']]
(root/'.execution/c1_evidence.json').write_text(json.dumps(c1))
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for st, f in [('G1.D1_diffab_arm','d1_evidence.json'),('G1.C1_collect_dedup_gates','c1_evidence.json')]:
    r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage',st,'--evidence',str(root/'.execution'/f)],capture_output=True,text=True)
    print(st, r.stdout.strip(), r.stderr.strip()[-300:])