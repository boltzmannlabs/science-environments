import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# Compute validated_at (max updated of completed non-superseded stages) and compare with review start
st = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)
validated_at = max((float(s.get('updated',0)) for s in st['stages'] if s.get('state')=='completed' and not s.get('superseded_by')), default=0)
latest_stage = max((s for s in st['stages'] if s.get('state')=='completed' and not s.get('superseded_by')), key=lambda s: float(s.get('updated',0)))
print("validated_at:", validated_at, "from stage:", latest_stage['id'])
rev = st['reviews'][0]
rid = rev.get('native_run_id') or rev.get('run_id')
print("review rid:", rid)

# review started_at from routing edges
ctl = json.loads((ROOT/"monitor/latest.json").read_text())
edges = {e['run_id']:e for e in ctl['routing']['edges']}
print("review edge:", json.dumps(edges.get(rid)))
print("review started_at:", edges.get(rid,{}).get('started_at'), " -> >= validated_at?", float(edges.get(rid,{}).get('started_at') or 0) >= validated_at)

# The benchmark-analyst ledger return key vs native delivered/edges
ba = [r for r in st['returns'] if r['worker']=='monoclonal-benchmark-analyst'][0]
print("\nbenchmark-analyst ledger return:", json.dumps(ba))
print("native delivered has 'task5_subagent'?", 'task5_subagent' in ctl['routing']['delivered_run_ids'])
print("benchmark-analyst edges:", [e for e in ctl['routing']['edges'] if e.get('specialist')=='monoclonal-benchmark-analyst'])
print("that edge delivered?", 'sa-1-c4a5e0e0' in ctl['routing']['delivered_run_ids'])

# Inspect ledger subcommand help for supported repair operations
for sub in ["import-return","record-review","reconcile","import-plan","status"]:
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), sub, "--help"], capture_output=True, text=True)
    print(f"\n=== {sub} help ===")
    print((r.stdout or r.stderr)[:1500])