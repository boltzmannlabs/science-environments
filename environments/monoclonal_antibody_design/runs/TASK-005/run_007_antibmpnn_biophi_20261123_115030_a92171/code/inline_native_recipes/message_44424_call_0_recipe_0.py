import json, subprocess, csv, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
print(run("reconcile")[1][:300])
# verify v3 outputs against contract
files = sorted((ROOT/"raw/tc05_v3").glob("*"))
print("tc05_v3 files:", [f.name for f in files])
rows = list(csv.DictReader(open(ROOT/"raw/tc05_v3/summary.csv")))
print({r["arm"]: r["prodigy_dG_kcal_mol"] for r in rows})
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev = {"outcome":"success",
 "summary": f"Prodigy predicted binding energy for all 7 arms (local CLI, deterministic; attempt 06cd48ad exit 0; earlier identical raw run f20c2a8e retained under raw/tc05/): dG {min(float(r['prodigy_dG_kcal_mol']) for r in rows):.1f} to {max(float(r['prodigy_dG_kcal_mol']) for r in rows):.1f} kcal/mol (CTRL-REF {rows[0]['prodigy_dG_kcal_mol'] if rows[0]['arm']=='CTRL-REF' else [r for r in rows if r['arm']=='CTRL-REF'][0]['prodigy_dG_kcal_mol']}; CTRL-MUT1 {[r for r in rows if r['arm']=='CTRL-MUT1'][0]['prodigy_dG_kcal_mol']}); predicted KD and Prodigy intermolecular contact counts recorded per arm. Prodigy is a prediction with its own error, never a measurement; never compared across predictors.",
 "artifacts": [{"path":"raw/tc05_v3/prodigy_inventory.json","sha256":sha("raw/tc05_v3/prodigy_inventory.json")},{"path":"raw/tc05_v3/summary.csv","sha256":sha("raw/tc05_v3/summary.csv")}] + [{"path": f"raw/tc05_v3/{f.name}", "sha256": sha(f"raw/tc05_v3/{f.name}")} for f in sorted((ROOT/"raw/tc05_v3").glob("*_prodigy.txt"))],
 "endpoints": [{"id":"EP-INT-05","status":"computed","value":{r["arm"]: float(r["prodigy_dG_kcal_mol"]) for r in rows},"definition":eps["EP-INT-05"]["definition"],"control_id":eps["EP-INT-05"]["control_id"],"evidence_path":"raw/tc05_v3/summary.csv"}]}
(ROOT/"execution/e-tc05-prodigy-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-tc05-prodigy-v3", "--evidence", str(ROOT/"execution/e-tc05-prodigy-v3_evidence.json"))
print("prodigy-v3:", rc, out[:250])