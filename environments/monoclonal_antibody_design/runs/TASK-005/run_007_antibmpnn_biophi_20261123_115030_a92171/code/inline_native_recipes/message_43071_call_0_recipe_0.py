import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

arts = []
for f in sorted((ROOT/"raw/tc02_v2").iterdir()):
    rel = f"raw/tc02_v2/{f.name}"
    if f.is_file(): arts.append({"path": rel, "sha256": sha(rel)})
rows = list((ROOT/"raw/tc02_v2/summary.csv").read_text().splitlines()[1:])
by_arm = {r.split(",")[0]: r.split(",") for r in rows}
def val(arm, i, cast=float):
    return cast(by_arm[arm][i])
ctrl = {arm: {"contacts": val(arm,1,int), "e1_contacts": val(arm,2,int), "hbonds": val(arm,4,int), "sb": val(arm,6,int), "severe": val(arm,8,int)} for arm in by_arm}
ev = {"outcome": "success",
 "summary": f"Interface chemistry computed for all 7 arms under the frozen counting string (explicit-hydrogen D-H...A >=120 deg; side-chain + backbone donors/acceptors; PRO N excluded): contacts 628-838; E1-scoped contacts 18-65; H-bonds 4-7; salt bridges 0 on every arm (template-frame geometry: VH D58 and antigen K169/mature, FL K187, are ~45 A apart, so the paper's L58D-K187 bridge is geometrically impossible in this template pose - disclosed as a template-vs-study difference, not evidence against the published bridge); severe clashes 0 on every arm; H-bond share (contacts denominator) 0.60-1.03% - qualitative-only vs the paper's ~67% unique-interaction denominator. CTRL-REF: {ctrl['CTRL-REF']}; CTRL-MUT1: {ctrl['CTRL-MUT1']}. Contact counts are not affinity.",
 "artifacts": arts,
 "endpoints": [
  {"id":"EP-INT-01","status":"computed","value":ctrl,"definition":eps["EP-INT-01"]["definition"],"control_id":eps["EP-INT-01"]["control_id"],"evidence_path":"raw/tc02_v2/summary.csv"},
  {"id":"EP-INT-02","status":"computed","value":{a: val(a,4,int) for a in by_arm},"definition":eps["EP-INT-02"]["definition"],"control_id":eps["EP-INT-02"]["control_id"],"evidence_path":"raw/tc02_v2/summary.csv"},
  {"id":"EP-INT-03","status":"computed","value":{a: val(a,5) for a in by_arm},"definition":eps["EP-INT-03"]["definition"],"control_id":eps["EP-INT-03"]["control_id"],"evidence_path":"raw/tc02_v2/summary.csv"},
  {"id":"EP-INT-04","status":"computed","value":{a: val(a,6,int) for a in by_arm},"definition":eps["EP-INT-04"]["definition"],"control_id":eps["EP-INT-04"]["control_id"],"evidence_path":"raw/tc02_v2/summary.csv"},
 ]}
(ROOT/"execution/e-tc02-chem-v2_evidence.json").write_text(json.dumps(ev, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "validate", "--stage", "e-tc02-chem-v2", "--evidence", str(ROOT/"execution/e-tc02-chem-v2_evidence.json")], capture_output=True, text=True)
print("e-tc02-chem-v2:", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:300])