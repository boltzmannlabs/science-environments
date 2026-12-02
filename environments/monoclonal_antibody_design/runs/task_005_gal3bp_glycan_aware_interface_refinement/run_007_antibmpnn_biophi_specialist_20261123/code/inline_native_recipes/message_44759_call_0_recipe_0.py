import json, subprocess, hashlib, sqlite3
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-netsolp'").fetchone()[0]); db.close()
spec["id"] = "e-netsolp-v2"; spec["kind"] = "manual"
spec["outputs"] = [{"path":"raw/seqq_v3/netsolp_results.csv"}]
spec["version"] = spec.get("version","") + " | MAIN-executed native job 6b05536eb5ae2f156e63e6ae (terminal Success, ~1 min); results CSV downloaded"
(ROOT/"execution/e-netsolp-v2.json").write_text(json.dumps(spec, indent=1))
rc, out = run("block", "--stage", "e-netsolp", "--reason", "Netsolp executed by MAIN as native job 6b05536eb5ae2f156e63e6ae (14 sequences = 7 arms x VH/VL; terminal Success); frozen stage declared the pre-rename path raw/seqq/netsolp.csv which no longer matches the versioned layout. Registration fix only; no recomputation.")
print("block:", rc, out[:150])
rc, out = run("replace-stage", "--stage", "e-netsolp", "--file", str(ROOT/"execution/e-netsolp-v2.json"), "--reason", "Same science: native Netsolp job 6b05536eb5ae2f156e63e6ae on the frozen 14-sequence input (sha-verified upload receipt 969e6693594a4b799d6c9bf99667bec7); manual-kind registration of the downloaded results; single slot = results CSV.")
print("replace:", rc, out[:200])
import csv
rows = list(csv.DictReader(open(ROOT/"raw/seqq_v3/netsolp_results.csv")))
seqs = json.load(open(ROOT/"raw/seqq_v3/arm_sequences.json"))
arm_of = {}
for arm, s in seqs.items():
    for i, r in enumerate(rows):
        if r["Sequence"] == s["VH"]: arm_of[f"{arm}_VH"] = float(r["predicted_solubility"])
        if r["Sequence"] == s["VL"]: arm_of[f"{arm}_VL"] = float(r["predicted_solubility"])
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev = {"outcome":"success",
 "summary": f"NetsolP solubility (prediction_type S) for all 14 chains (7 arms x VH/VL): predicted solubility {min(arm_of.values()):.3f}-{max(arm_of.values()):.3f} (CTRL-REF VH {arm_of['CTRL-REF_VH']:.3f} / VL {arm_of['CTRL-REF_VL']:.3f}; CTRL-MUT1 VH {arm_of['CTRL-MUT1_VH']:.3f} / VL {arm_of['CTRL-MUT1_VL']:.3f}); per-model ensemble values and physicochemical properties (length, MW, pI, composition) in the results CSV. Heuristic prediction, not a measurement; same scanner for all arms.",
 "artifacts":[{"path":"raw/seqq_v3/netsolp_results.csv","sha256":sha("raw/seqq_v3/netsolp_results.csv")},{"path":"raw/seqq_v3/netsolp_input.csv","sha256":sha("raw/seqq_v3/netsolp_input.csv")}],
 "endpoints":[{"id":"EP-SEQ-05","status":"computed","value":arm_of,"definition":eps["EP-SEQ-05"]["definition"],"control_id":eps["EP-SEQ-05"]["control_id"],"evidence_path":"raw/seqq_v3/netsolp_results.csv"}]}
(ROOT/"execution/e-netsolp-v2_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-netsolp-v2", "--evidence", str(ROOT/"execution/e-netsolp-v2_evidence.json"))
print("validate:", rc, out[:250])