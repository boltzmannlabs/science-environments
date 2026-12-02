import json, hashlib, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
out_dir = root/'runs/out_h3l3_n32'
tdir = sorted(out_dir.glob('w3_h3l3_codesign_h3l3/stage0_complex.pdb_*'))[-1]
pdbs = sorted((tdir/'MultipleCDRs').glob('[0-9][0-9][0-9][0-9].pdb'))
man = {'node':'G1.D1 DiffAb raw output directory manifest','raw_dir':'runs/out_h3l3_n32','run_dir':tdir.name,
       'seed':20261123,'batch':8,'n_design_pdbs':len(pdbs),'ref':'MultipleCDRs/REF1.pdb',
       'files':{str(p.relative_to(root)): sha(p) for p in pdbs}}
(out_dir/'OUT_MANIFEST.json').write_text(json.dumps(man, indent=1)+'\n')
ev = json.load(open(root/'.execution/d1_evidence.json'))
ev['artifacts'].insert(0, {'path':'runs/out_h3l3_n32/OUT_MANIFEST.json','sha256':sha(out_dir/'OUT_MANIFEST.json')})
ev['summary'] += f' OUT_MANIFEST.json lists {len(pdbs)} design PDB hashes.'
(root/'.execution/d1_evidence.json').write_text(json.dumps(ev))
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for st, f in [('G1.D1_diffab_arm','d1_evidence.json'),('G1.C1_collect_dedup_gates','c1_evidence.json')]:
    r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage',st,'--evidence',str(root/'.execution'/f)],capture_output=True,text=True)
    print(st, r.stdout.strip(), r.stderr.strip()[-200:])