#!/usr/bin/env python3
"""GearBind BindDDG adapter for task021: score released HCDR3 point mutants.

Inputs are frozen panel rows (no labels). Each mutant PDB is the cleaned native
VH/VL/PD-1 complex with one heavy-chain substitution at the frozen renumbered position.
"""
import argparse, csv, json, os, shutil, subprocess, hashlib, datetime
from pathlib import Path
import yaml

ROOT = Path(os.environ.get("TASK_ROOT", "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_021_abdesign_antibody_binding_retention/run_002_cleanledger_20261129T113300Z"))
SRC = ROOT / "src/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z"
GEAR = Path("/home/boltzmann10/.sci/cache/scratch/GearBind")
PY = Path("/home/boltzmann10/anaconda3/envs/gearbind_gpu/bin/python")
CKPT = [str(GEAR / "checkpoints/new-gearbind-model-weights" / f"bindddg{i}.pth") for i in range(5)]
WORK = SRC / "raw/gearbind"
AA3 = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY','H':'HIS','I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER','T':'THR','W':'TRP','Y':'TYR','V':'VAL'}

p = argparse.ArgumentParser()
p.add_argument('--parent', choices=['5GGS','6XKR'], required=True)
p.add_argument('--limit', type=int, default=0)
p.add_argument('--version-tag', type=str, default='v1')
a = p.parse_args()

rows = [r for r in csv.DictReader(open(SRC/'inputs/frozen_panel.csv')) if r['parent_pdb'] == a.parent]
if a.limit:
    rows = rows[:a.limit]
parent_pdb = SRC/'inputs/structures'/f'{a.parent}_VH_VL_PD1.pdb'
base_lines = parent_pdb.read_text().splitlines()
WORK.mkdir(parents=True, exist_ok=True)
run_id = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
run_dir = WORK / f"{a.parent}_{run_id}"
(run_dir/'pdbs').mkdir(parents=True)

records = []
for r in rows:
    pos = int(r['renumbered_position_1based'])
    new = r['new_residue']
    name = r['stable_id']
    new_resname = AA3[new]
    # Unified atom set: keep parent residue's atom names so TorchDrug graph node counts stay identical.
    parent_atom_names = sorted({line[12:16].strip() for line in base_lines
                                if line.startswith('ATOM') and line[21]=='A' and int(line[22:26])==pos})
    out_lines = []
    changed = 0
    for line in base_lines:
        if line.startswith('ATOM') and line[21] == 'A' and int(line[22:26]) == pos:
            line = line[:17] + new_resname + line[20:]
            changed += 1
        out_lines.append(line)
    if changed == 0:
        raise RuntimeError(f'{name}: no heavy-chain atoms at position {pos}')
    (run_dir/'pdbs'/f'{name}.pdb').write_text('\n'.join(out_lines)+'\n')
    records.append({'stable_id':name,'parent_pdb':a.parent,'pos':pos,'orig':r['orig_residue'],'new':new,
                    'pdb':str(run_dir/'pdbs'/f'{name}.pdb'),
                    'sha256':hashlib.sha256((run_dir/'pdbs'/f'{name}.pdb').read_bytes()).hexdigest()})

split = '1n8z_renum.pdb_HL_C'  # GearBind HER2 dataset class hardcodes this split stem
data_dir = run_dir/split/'data'; data_dir.mkdir(parents=True)
shutil.copy2(parent_pdb, data_dir/'parent.pdb')
csvrows = []
for rec in records:
    shutil.copy2(rec['pdb'], data_dir/f"{rec['stable_id']}.pdb")
    csvrows.append({'pdb_id':split,'mutation':f"{rec['orig']}A{rec['pos']}{rec['new']}",'chain_a':'AB','chain_b':'C',
                    'wt_protein':'parent.pdb','mt_protein':f"{rec['stable_id']}.pdb",'ddG':0.0})
csv_path = run_dir/split/'data.csv'
with open(csv_path,'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['pdb_id','mutation','chain_a','chain_b','wt_protein','mt_protein','ddG'])
    w.writeheader(); w.writerows(csvrows)
cfg = {
  'dataset':{'class':'HER2','path':str(run_dir),'node_feature':'residue_symbol',
             'residue_feature':'default','split':{'test_set':split}},
  'task':{'class':'BindingAffinityChange',
          'model':{'class':'DDGPredictor','hidden_dim':128,'pair_dim':64,'max_relpos':32,'num_layers':2},
          'normalization':False,'task':['ddG'],'criterion':'mse','metric':['mae','rmse','spearmanr','pearsonr']},
  'optimizer':{'class':'Adam','lr':1e-4},
  'engine':{'gpus':[0],'batch_size':1},
  'checkpoints':CKPT,
}
cfgp = run_dir/'predict.yaml'; cfgp.write_text(yaml.safe_dump(cfg,sort_keys=False))
env=os.environ.copy(); env['PYTHONPATH']=str(GEAR)
cmd=[str(PY),str(GEAR/'script/predict.py'),'-c',str(cfgp)]
res=subprocess.run(cmd,cwd=str(run_dir),text=True,capture_output=True,env=env,timeout=1800)
(run_dir/'stdout.txt').write_text(res.stdout); (run_dir/'stderr.txt').write_text(res.stderr)
if res.returncode != 0:
    raise RuntimeError(f'GearBind failed rc={res.returncode}: {res.stderr[-3000:]}')
outcsv=next(run_dir.glob('BindDDG_HER2_*.csv'),None)
if outcsv is None:
    raise RuntimeError('GearBind produced no output CSV; files: '+str([p.name for p in run_dir.iterdir()]))
byid={Path(k).stem:v for k,v in csv.DictReader(open(outcsv)).items()} if False else {}
for row in csv.DictReader(open(outcsv)):
    byid[Path(row['pdb']).stem]=row
scores=[]
for rec in records:
    row=byid.get(rec['stable_id'])
    vals=[float(v) for k,v in row.items() if k.startswith('DDGPredictor_')] if row else []
    raw=sum(vals)/len(vals) if vals else None
    scores.append({'stable_id':rec['stable_id'],'parent_pdb':a.parent,'raw_score':raw,
                   'oriented_score':(-raw if raw is not None else None),'preparation':'cleaned_native_reference',
                   'scorer':'GearBind-BindDDG','status':'scored' if raw is not None else 'failed'})
out=run_dir/'scores.json'
out.write_text(json.dumps({'created_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
  'scorer':'GearBind BindDDG (5-checkpoint ensemble, native backbone single-point preparation)',
  'checkpoints':[{'path':c,'sha256':hashlib.sha256(Path(c).read_bytes()).hexdigest()} for c in CKPT],
  'parent':a.parent,'scheduled':len(rows),'scored':sum(s['status']=='scored' for s in scores),
  'failed':sum(s['status']=='failed' for s in scores),'run_dir':str(run_dir),'scores':scores},indent=2))
canonical = SRC/'raw'/f'scores_{a.parent}.json'
canonical.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(out, canonical)
print(json.dumps({'run_dir':str(run_dir),'scheduled':len(rows),'scored':sum(s['status']=='scored' for s in scores),
                  'failed':sum(s['status']=='failed' for s in scores),'scores_path':str(out)},indent=2))
