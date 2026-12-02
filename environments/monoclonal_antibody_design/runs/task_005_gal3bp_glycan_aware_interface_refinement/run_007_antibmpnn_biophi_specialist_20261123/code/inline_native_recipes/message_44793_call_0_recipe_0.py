import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
ev = json.loads((ROOT/"execution/e-stabddg-optional-v2_evidence.json").read_text())
ev["endpoints"] = [{"id":"EP-SEQ-06","status":"negative","value":None,
 "reason":"Checked non-applicability: the deployed stability-binding-ddg interface takes mutation SITES and selects replacement amino acids itself (contract text verified; single returned variant = L58Y with DDG -1.65 kcal/mol, not the Mut1 L58D). The exact published-control delta (VH L58D + VL Y91D) therefore cannot be requested through this tool, and the deployed sign convention cannot be validated against a variant of known expected direction. Pre-registered fallback applied: drop the optional tier for the whole branch; retained L58Y result as disclosed context only. Absence does not weaken the required endpoint set.",
 "definition": json.load(open(ROOT/"execution/plan.json"))["endpoints"] and next(e for e in json.load(open(ROOT/"execution/plan.json"))["endpoints"] if e["id"]=="EP-SEQ-06")["definition"],
 "control_id": next(e for e in json.load(open(ROOT/"execution/plan.json"))["endpoints"] if e["id"]=="EP-SEQ-06")["control_id"],
 "evidence_path":"raw/stabddg/stabddg_tier_note.json"}]
(ROOT/"execution/e-stabddg-optional-v2_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-stabddg-optional-v2", "--evidence", str(ROOT/"execution/e-stabddg-optional-v2_evidence.json"))
print("validate:", rc, out[:250])