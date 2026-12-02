import json, hashlib, re, subprocess, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

# --- repurpose existing prodigy raw text: parse -17.2 style lines ---
rows = []
ver = "prodigy local CLI (anaconda base; executed in attempt f20c2a8e)"
for f in sorted((ROOT/"raw/tc05").glob("*_prodigy.txt")):
    arm = f.name.replace("_prodigy.txt","")
    txt = f.read_text()
    m = re.search(r"Predicted binding affinity \(kcal\.mol-1\):\s*([-+]?\d+\.?\d*)", txt)
    kd = re.search(r"Predicted dissociation constant \(M\) at 25\.0[^:]*:\s*([0-9.e\-+]+)", txt)
    nc = re.search(r"No\. of intermolecular contacts:\s*(\d+)", txt)
    rows.append([arm, float(m.group(1)) if m else None, float(kd.group(1)) if kd else None, int(nc.group(1)) if nc else None, ver])
with open(ROOT/"raw/tc05/summary_parsed.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["arm","prodigy_dG_kcal_mol","predicted_KD_M_at_25C","intermolecular_contacts","version"]); w.writerows(rows)
print({r[0]: r[1] for r in rows})
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev = {"outcome":"success",
 "summary": f"Prodigy predicted binding energy parsed from the raw CLI outputs (post-processing parser fix only; the computation itself completed in attempt f20c2a8e): dG {min(r[1] for r in rows):.1f} to {max(r[1] for r in rows):.1f} kcal/mol across the 7 arms (CTRL-REF {rows[0][1]}); Prodigy NIS-class intermolecular contacts 100-184. Prodigy is a prediction with its own error, never a measurement; values never compared across predictors.",
 "artifacts": [{"path":"raw/tc05/summary_parsed.csv","sha256":sha("raw/tc05/summary_parsed.csv")}] + [{"path": f"raw/tc05/{f.name}", "sha256": sha(f"raw/tc05/{f.name}")} for f in sorted((ROOT/"raw/tc05").glob("*_prodigy.txt"))],
 "endpoints": [{"id":"EP-INT-05","status":"computed","value":{r[0]: r[1] for r in rows},"definition":eps["EP-INT-05"]["definition"],"control_id":eps["EP-INT-05"]["control_id"],"evidence_path":"raw/tc05/summary_parsed.csv"}]}
(ROOT/"execution/e-tc05-prodigy_evidence.json").write_text(json.dumps(ev, indent=1))
print(run("reconcile")[1][:150])
rc, out = run("validate", "--stage", "e-tc05-prodigy", "--evidence", str(ROOT/"execution/e-tc05-prodigy_evidence.json"))
print("validate prodigy:", rc, out[:250])