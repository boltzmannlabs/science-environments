import json, hashlib, sqlite3, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# Load original payload, re-key with authentic native ID, recompute artifact hashes relative-wise,
# and use distinct finding IDs to isolate the re-key question from task2's finding collision.
dbp = ROOT/".execution/ledger.sqlite3"
con = sqlite3.connect(f"file:{dbp}?mode=ro", uri=True)
orig = json.loads(con.execute("SELECT payload FROM returns WHERE run_id='task5_subagent'").fetchone()[0])
con.close()

payload = dict(orig)
payload['native_run_id'] = 'sa-1-c4a5e0e0'
payload['run_id'] = 'task5_subagent'  # shared campaign label stays; native_run_id drives ledger key
# normalize artifact paths to root-relative if needed (artifact() uses output_path -> root/path)
arts=[]
for a in payload.get('artifacts',[]):
    p=Path(a['path'])
    rel = str(p.relative_to(ROOT)) if p.is_absolute() and p.is_relative_to(ROOT) else a['path']
    arts.append({'path':rel,'sha256':a['sha256']})
payload['artifacts']=arts
# distinct finding IDs to test re-key mechanism cleanly
newfindings=[]
for f in payload.get('findings',[]):
    f2=dict(f); f2['finding_id']=f['finding_id']+'-nativekey'
    newfindings.append(f2)
payload['findings']=newfindings

pfile = ROOT/"raw/benchmark_analyst_return_nativekey.json"
pfile.write_text(json.dumps(payload, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "import-return", "--file", str(pfile)], capture_output=True, text=True)
print("returncode:", r.returncode)
print("stdout:", r.stdout)
print("stderr:", r.stderr)