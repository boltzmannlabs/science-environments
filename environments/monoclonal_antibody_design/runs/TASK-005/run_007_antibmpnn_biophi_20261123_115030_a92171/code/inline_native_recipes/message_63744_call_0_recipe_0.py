import json, subprocess
from pathlib import Path
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
rp=REC/'research/import_preflight_reviewer.json'; rec=json.loads(rp.read_text())
rec['findings'][0]['sources']=['assignment context: preflight coverage receipt for recovery ledger; results/review_manifest.json (reference only, not reopened)']
rp.write_text(json.dumps(rec,indent=1))
Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,L,"--root",str(REC),a,*x],capture_output=True,text=True)
r=run('import-return','--file',str(rp)); print("import:",r.returncode,r.stdout.strip()[:160])
for f in rec['findings']:
    fid=f['finding_id']; st=f.get('affected_stages',[]) or ['result_review']
    d=run('decide','--finding-id',fid,'--decision','incorporated','--reason','Preflight role-coverage receipt; not a scientific re-review; result review sa-0-80ce0e15 preserved.','--stages',','.join(st))
    print("decide",fid,d.returncode)
print("reasons:",json.loads(run('status').stdout)['completion']['reasons'][:8])