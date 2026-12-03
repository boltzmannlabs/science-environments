import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
import shutil, hashlib, sqlite3
shutil.copy("/home/boltzmann10/.sci/workspace/outputs/output-7.csv", ROOT/"raw/stabddg/VH_pos58_toolselected_variant.csv")
# record stabddg outcome
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-stabddg-optional'").fetchone()[0]); db.close()
spec["id"] = "e-stabddg-optional-v2"; spec["kind"] = "manual"
spec["outputs"] = [{"path":"raw/stabddg/VH_pos58_toolselected_variant.csv"}, {"path":"raw/stabddg/stabddg_tier_note.json"}]
(ROOT/"execution/e-stabddg-optional-v2.json").write_text(json.dumps(spec, indent=1))
note = {"tier": "optional EP-SEQ-06", "outcome": "NOT APPLICABLE for the exact published-control comparison",
 "job": "6b05549be20bc548f6f5046a (terminal Success, ~23 s)",
 "finding": "The deployed stability-binding-ddg interface takes mutation SITES and selects replacement amino acids itself (contract: 'Every generated variant changes all selected sites, choosing a different amino acid at each site'). The single returned variant carries L58Y (DDG -1.65 kcal/mol), NOT the Mut1 L58D. Therefore the exact VH L58D + VL Y91D control delta cannot be requested through this tool, and the deployed sign convention cannot be verified against a variant of known expected direction.",
 "action": "Optional tier dropped per the frozen fallback rule (sign unverifiable on first batch -> drop for the whole branch; required set unaffected). The L58Y tool-selected variant result is retained as disclosed context only and is NOT labeled as Mut1. VL job not submitted (no scientific value for the exact control; avoids pointless spend).",
 "uploads": ["VH_ag_AB.pdb receipt bbfea3b7794041978a954fd71db1a1d8"]}
(ROOT/"raw/stabddg/stabddg_tier_note.json").write_text(json.dumps(note, indent=1))
rc, out = run("block", "--stage", "e-stabddg-optional", "--reason", "Optional tier evaluated and dropped per frozen fallback: deployed wrapper selects its own replacement amino acids (returned L58Y, not the Mut1 L58D), so the exact published-control delta is not requestable and the sign convention is unverifiable. Job 6b05549be20bc548f6f5046a terminal Success; result retained as disclosed context.")
print("block:", rc, out[:150])
rc, out = run("replace-stage", "--stage", "e-stabddg-optional", "--file", str(ROOT/"execution/e-stabddg-optional-v2.json"), "--reason", "Same optional tier; manual-kind registration of the tool output + tier note. No recomputation.")
print("replace:", rc, out[:200])
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev = {"outcome":"negative",
 "summary": "Optional Stability-Binding DDG tier: attempted (job 6b05549be20bc548f6f5046a, terminal Success) and found NOT APPLICABLE for the exact Mut1 comparison - the deployed interface chooses replacement amino acids itself (L58Y returned, not L58D). Dropped per the pre-registered fallback (sign unverifiable on first batch); retained as context. Absence does not weaken the required endpoint set (EP-SEQ-06 optional).",
 "artifacts":[{"path":"raw/stabddg/VH_pos58_toolselected_variant.csv","sha256":sha("raw/stabddg/VH_pos58_toolselected_variant.csv")},{"path":"raw/stabddg/stabddg_tier_note.json","sha256":sha("raw/stabddg/stabddg_tier_note.json")}],
 "endpoints":[]}
(ROOT/"execution/e-stabddg-optional-v2_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-stabddg-optional-v2", "--evidence", str(ROOT/"execution/e-stabddg-optional-v2_evidence.json"))
print("validate:", rc, out[:250])
# MD progress
log = ROOT/"raw/tc04/md_run_log.json"
if log.exists():
    d = json.load(open(log)); done = sum(1 for v in d["replicas"].values() if v["status"] in ("done","exists"))
    print(f"MD: {done}/21 replicas complete")
else:
    print("MD log not yet written")
r = subprocess.run(["tail","-3",str(ROOT/".execution/attempts/3d6b36d64d3f4f139a2270d12beb346d/output.log")], capture_output=True, text=True)
print(r.stdout)