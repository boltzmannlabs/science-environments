import json, hashlib, shutil, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
RUN=REC/"run_001_antibmpnn_interface_refinement"
Py="/home/boltzmann10/anaconda3/bin/python"
Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)

# Copy all leaf-referenced artifacts into recovery root under research/source_snapshots, verify hashes
snap=REC/'research/source_snapshots'; snap.mkdir(parents=True,exist_ok=True)
copies=[]
for e in json.loads((REC/'native_returns/manifest.json').read_text()):
    p=REC/e['path']
    try: rec=json.loads(p.read_text())
    except Exception: continue
    for a in rec.get('artifacts',[]):
        src=Path(a['path']); 
        if src.exists():
            dst=snap/src.name
            if not dst.exists(): shutil.copy2(src,dst)
            h=hashlib.sha256(dst.read_bytes()).hexdigest()
            copies.append({'name':src.name,'reported':a['sha256'],'actual':h,'ok':h==a['sha256'],'dst':str(dst.relative_to(REC))})
bad=[c for c in copies if not c['ok']]
print("artifact snapshots:",len(copies),"hash-mismatches:",len(bad))
for c in bad: print(" ",c)
(REC/'research/source_snapshots/manifest.json').write_text(json.dumps(copies,indent=1))

# Import the four leaf returns, rewriting artifact paths to recovery-root copies so ledger artifact() verifies
mf=json.loads((REC/'native_returns/manifest.json').read_text())
for e in mf:
    if e['worker']=='monoclonal-research-coordinator': continue
    rec=json.loads((REC/e['path']).read_text())
    newa=[]
    for a in rec.get('artifacts',[]):
        nm=Path(a['path']).name
        c=next((x for x in copies if x['name']==nm),None)
        newa.append({'path':c['dst'] if c else a['path'],'sha256':a['sha256']})
    rec['artifacts']=newa
    rp=REC/'research'/f'import_{e["run_id"]}.json'; rp.write_text(json.dumps(rec,indent=1))
    r=run('import-return','--file',str(rp))
    print("import",e['worker'],r.returncode,r.stdout.strip()[:160])