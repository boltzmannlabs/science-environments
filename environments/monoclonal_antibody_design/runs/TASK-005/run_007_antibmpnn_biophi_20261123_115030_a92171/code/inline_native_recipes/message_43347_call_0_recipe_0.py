import json, subprocess, sqlite3
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
plan = json.load(open(ROOT/"execution/plan.json"))
ep = next(e for e in plan["endpoints"] if e["id"]=="EP-SEQ-04")
print("EP-SEQ-04 required flag:", ep.get("required"))
# In the plan, EP-SEQ-04 was declared with required=False (optional due to non-coverage). The validator rejects 'unavailable' for REQUIRED endpoints only; if it's rejecting here, the plan may have it as required via default. Check the frozen plan JSON in the ledger's stored plan.
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
stored = json.loads(db.execute("SELECT value FROM meta WHERE key='plan'").fetchone()[0]); db.close()
ep2 = next(e for e in stored["endpoints"] if e["id"]=="EP-SEQ-04")
print("stored plan EP-SEQ-04 required:", ep2.get("required"))
# A negative-with-reason outcome is allowed: use outcome negative style? The contract: 'A genuinely checked negative can use outcome: negative and endpoint status negative with evidence-backed reason'. Set EP-SEQ-04 as computed->negative? It's a coverage gap; the analyst contract says "Omit; never claim reduced immunogenicity" and minimum spine marks it required... The scout/reviewer recorded it as labeled non-coverage and the plan declared required False. Verify: 
print("plan required defaults check: count endpoints with required False:", [e["id"] for e in stored["endpoints"] if e.get("required") is False])