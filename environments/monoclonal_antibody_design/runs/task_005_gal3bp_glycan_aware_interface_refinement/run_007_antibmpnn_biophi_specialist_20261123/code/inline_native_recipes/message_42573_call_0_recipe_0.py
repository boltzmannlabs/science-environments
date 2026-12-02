import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
an = json.load(open(ROOT/"raw/tc01/CTRL-REF_s1_v2/s1_analysis.json"))
# s1_receipt.json as the slot-1-style evidence file inside the dir
receipt = {
 "job_id": "6b045803e20bc548f6f4f2d7", "job_name": "Multimer_Structure_Prediction",
 "experiment_name": "Multimer Structure Prediction - 20261123-151306Z - 96c644",
 "input": "raw/tc01/ctrl_s1_input.txt (colon-joined VH:VL:mature-antigen built programmatically from ref_rank1_clean.pdb + controls.json)",
 "terminal": "Success confirmed 2026-11-23 (~13.9 min); output.zip downloaded and extracted to raw/tc01/CTRL-REF_s1_v2/",
 "void_prior_submission": "6b0456d2b5ae2f156e63d473 VOID (corrupted hand-typed input; recorded failed; never used)",
 "pass_rule": "interface recovered (antibody placed on E1/template interface) + ipTM recorded",
 "result": "PASS: all 5 AFM models place the Fv on the E1/template interface (modes on-E1/template); E1 retained 16/16 residues; full mature antigen 1-567 retained (no truncation this run); rank1 ipTM 0.30 (weak de novo confidence consistent with the fresh-campaign weak-negative regime 0.26-0.32)",
 "per_model": {m["rank"]: {"iptm": m["iptm"], "mode": m["mode"], "E1_residues_contacted": m["E1_residues_contacted"]} for m in an["models"]},
}
(ROOT/"raw/tc01/CTRL-REF_s1_v2/s1_receipt.json").write_text(json.dumps(receipt, indent=1))
ev = {"outcome":"success",
 "summary": "CTRL-S1 fresh positive control PASS: Multimer_Structure_Prediction job 6b045803e20bc548f6f4f2d7 (corrected programmatic input; prior void submission 6b0456d2... recorded failed and never used) terminal Success in ~14 min; 5 AF2-M v3 models; ALL 5 place the Fv on the E1/template interface; E1 (mature 202-281) retained 16/16; full 567-residue mature antigen retained (no platform truncation this run); rank1 ipTM 0.30, all-model ipTM 0.30/0.27/0.27/0.27/0.27-class weak de novo confidence (consistent with the documented weak-negative regime for this Ab-Ag pair). Reference-frame recovery is additionally evidenced by the built-arms verification (CTRL-REF: 29 interface residues incl. E1 contacts, 0 severe clashes).",
 "artifacts": [{"path": "raw/tc01/CTRL-REF_s1_v2/s1_analysis.json", "sha256": sha("raw/tc01/CTRL-REF_s1_v2/s1_analysis.json")},
               {"path": "raw/tc01/CTRL-REF_s1_v2/s1_receipt.json", "sha256": sha("raw/tc01/CTRL-REF_s1_v2/s1_receipt.json")},
               {"path": "raw/tc01/ctrl_s1_input.txt", "sha256": sha("raw/tc01/ctrl_s1_input.txt")}],
 "endpoints": [{"id":"EP-INT-06","status":"computed","value":{"rank1_iptm":0.30,"modes":"5/5 on-E1/template","e1_retained":True,"antigen_range":[1,567]},"definition":eps["EP-INT-06"]["definition"],"control_id":eps["EP-INT-06"]["control_id"],"evidence_path":"raw/tc01/CTRL-REF_s1_v2/s1_analysis.json"}]}
(ROOT/"execution/e-s1-control-v2_evidence.json").write_text(json.dumps(ev, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "validate", "--stage", "e-s1-control-v2", "--evidence", str(ROOT/"execution/e-s1-control-v2_evidence.json")], capture_output=True, text=True)
print("e-s1-control-v2:", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:300])
d = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)
print([(s["id"], s["state"]) for s in d["stages"] if s["state"] not in ("planned",)])