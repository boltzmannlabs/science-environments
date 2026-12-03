import json, subprocess, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
ev = json.loads((ROOT/"execution/e-tc02-chem-v3_evidence.json").read_text())
rows = list(csv.DictReader(open(ROOT/"raw/tc02_v2/summary_v2.csv")))
by = {r["arm"]: r for r in rows}
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev["endpoints"].append({"id":"EP-ACC-05","status":"computed","value":{a: int(by[a]["severe_clashes_lt2A"]) for a in by},"definition":eps["EP-ACC-05"]["definition"],"control_id":eps["EP-ACC-05"]["control_id"],"evidence_path":"raw/tc02_v2/summary_v2.csv"})
(ROOT/"execution/e-tc02-chem-v3_evidence.json").write_text(json.dumps(ev, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "validate", "--stage", "e-tc02-chem-v3", "--evidence", str(ROOT/"execution/e-tc02-chem-v3_evidence.json")], capture_output=True, text=True)
print("validate tc02-v3:", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:200])