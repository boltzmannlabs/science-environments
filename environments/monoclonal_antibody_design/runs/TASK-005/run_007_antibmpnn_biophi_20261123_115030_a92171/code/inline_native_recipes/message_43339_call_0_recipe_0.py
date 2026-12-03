import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
ev = json.loads((ROOT/"execution/e-seq-quality-v3_evidence.json").read_text())
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev["endpoints"].append({"id":"EP-SEQ-02","status":"computed","value":"per-position VH/VL mutation records restricted to CDR windows; 40 candidates in inputs/candidate_mutation_record.csv (5 evaluated arms subset)","definition":eps["EP-SEQ-02"]["definition"],"control_id":eps["EP-SEQ-02"]["control_id"],"evidence_path":"inputs/candidate_mutation_record.csv"})
(ROOT/"execution/e-seq-quality-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-seq-quality-v3", "--evidence", str(ROOT/"execution/e-seq-quality-v3_evidence.json"))
print("seqq-v3:", rc, out[:250])
d = json.loads(run("status")[1]); print([(s["id"], s["state"]) for s in d["stages"] if s["state"] not in ("planned","blocked","failed")])