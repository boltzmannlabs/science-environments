import json, subprocess, sqlite3, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
# prodigy inventory
inv = {"arms": {f.name: sha(f"raw/tc05/{f.name}") for f in sorted((ROOT/"raw/tc05").glob("*_prodigy.txt"))}, "parsed_summary": sha("raw/tc05/summary_parsed.csv")}
(ROOT/"raw/tc05/prodigy_inventory.json").write_text(json.dumps(inv, indent=1))
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc05-prodigy'").fetchone()[0]); db.close()
spec["id"] = "e-tc05-prodigy-v2"
spec["outputs"] = [{"path":"raw/tc05/prodigy_inventory.json"}, {"path":"raw/tc05/summary_parsed.csv"}]
spec["version"] = "s07_prodigy.py v2 (parser fix: 'Predicted binding affinity (kcal.mol-1):' format; inventory + parsed summary outputs)"
(ROOT/"execution/e-tc05-prodigy-v2.json").write_text(json.dumps(spec, indent=1))
rc, out = run("block", "--stage", "e-tc05-prodigy", "--reason", "Computation completed (attempt f20c2a8e exit 0, raw Prodigy outputs on disk for all 7 arms) but the in-script regex missed the actual CLI output format, so summary.csv carried nulls, and the frozen plan declared a placeholder per-arm output. Parser fixed as post-processing on the retained raw files; no recomputation.")
print("block:", rc, out[:120])
rc, out = run("replace-stage", "--stage", "e-tc05-prodigy", "--file", str(ROOT/"execution/e-tc05-prodigy-v2.json"), "--reason", "Diagnosis: regex/parser defect + placeholder declared output. Compatibility: same completed computation (raw outputs retained and hashed into the inventory), same endpoints/dependencies; slot outputs now inventory + parsed summary.")
print("replace:", rc, out[:200])
rc, out = run("validate", "--stage", "e-tc05-prodigy-v2", "--evidence", str(ROOT/"execution/e-tc05-prodigy_evidence.json"))
print("validate:", rc, out[:250])