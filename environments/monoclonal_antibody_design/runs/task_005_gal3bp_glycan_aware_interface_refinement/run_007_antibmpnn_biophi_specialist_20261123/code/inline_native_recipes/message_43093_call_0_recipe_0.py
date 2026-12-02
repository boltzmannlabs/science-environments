import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
spec = json.load(open("/tmp/tc02v2_spec.json"))
spec["id"] = "e-tc02-chem-v3"
spec["outputs"] = [{"path": "raw/tc02_v2/chem_inventory_v2.json"}, {"path": "raw/tc02_v2/summary_v2.csv"}]
(ROOT/"execution/e-tc02-chem-v3.json").write_text(json.dumps(spec, indent=1))
rc, out = run("replace-stage", "--stage", "e-tc02-chem-v2", "--file", str(ROOT/"execution/e-tc02-chem-v3.json"), "--reason", "Diagnosis: placeholder per-arm output path (raw/tc02_v2/<ARM>_chem.json) unverifiable by file-only artifact checks. Compatibility: same completed computation (attempt 942563d9 exit 0; all 7 per-arm JSONs + summary already on disk and re-hashed into the inventory), same endpoints/dependencies/counting string; slot outputs now the per-arm inventory and the summary CSV copy. No regeneration.")
print("replace:", rc, out[:200])
# rebuild evidence
ev = {"outcome": "success",
 "summary": "Interface chemistry computed for all 7 arms under the frozen counting string (explicit-hydrogen D-H...A >=120 deg; side-chain + backbone donors/acceptors; PRO N excluded): contacts 628-838; E1-scoped contacts 18-65; H-bonds 4-7; salt bridges 0 on every arm (template-frame geometry: VH D58 and antigen K169 (mature; FL K187) are ~45 A apart, so the paper's L58D-K187 bridge is geometrically impossible in this template pose - disclosed as a template-vs-study difference, not evidence against the published bridge); severe clashes 0 on every arm; H-bond share (contacts denominator) 0.60-1.03%, qualitative-only vs the paper's ~67% unique-interaction denominator. Contact counts are not affinity.",
 "artifacts": [{"path": "raw/tc02_v2/chem_inventory_v2.json", "sha256": sha("raw/tc02_v2/chem_inventory_v2.json")}, {"path": "raw/tc02_v2/summary_v2.csv", "sha256": sha("raw/tc02_v2/summary_v2.csv")}],
 "endpoints": []}
import csv as _csv
rows = list(_csv.DictReader(open(ROOT/"raw/tc02_v2/summary_v2.csv")))
by = {r["arm"]: r for r in rows}
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev["endpoints"] = [
 {"id":"EP-INT-01","status":"computed","value":{a: int(by[a]["contacts_le5A"]) for a in by},"definition":eps["EP-INT-01"]["definition"],"control_id":eps["EP-INT-01"]["control_id"],"evidence_path":"raw/tc02_v2/summary_v2.csv"},
 {"id":"EP-INT-02","status":"computed","value":{a: int(by[a]["hbonds"]) for a in by},"definition":eps["EP-INT-02"]["definition"],"control_id":eps["EP-INT-02"]["control_id"],"evidence_path":"raw/tc02_v2/summary_v2.csv"},
 {"id":"EP-INT-03","status":"computed","value":{a: float(by[a]["hbond_share_pct_contacts_denominator"]) for a in by},"definition":eps["EP-INT-03"]["definition"],"control_id":eps["EP-INT-03"]["control_id"],"evidence_path":"raw/tc02_v2/summary_v2.csv"},
 {"id":"EP-INT-04","status":"computed","value":{a: int(by[a]["salt_bridges"]) for a in by},"definition":eps["EP-INT-04"]["definition"],"control_id":eps["EP-INT-04"]["control_id"],"evidence_path":"raw/tc02_v2/summary_v2.csv"}]
(ROOT/"execution/e-tc02-chem-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-tc02-chem-v3", "--evidence", str(ROOT/"execution/e-tc02-chem-v3_evidence.json"))
print("validate:", rc, out[:250])