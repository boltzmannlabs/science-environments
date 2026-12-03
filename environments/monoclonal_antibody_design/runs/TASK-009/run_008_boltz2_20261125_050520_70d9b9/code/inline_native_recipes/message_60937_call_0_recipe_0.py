import hashlib, os, json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
plan_sha="f73ec6b05071a79568a964db375b13d5ae73144ec15ba0eb6f5c8fd30168ee91"
results_sha="0d4bd4b45589de45a8242268b5bfa8c65a7e0afd2ea2ee025c0878b456b9c0fb"
# freeze a compact review manifest with hashes of all deliverables + plan/results snapshot
manifest={"task_id":"task_009_trem2_scfv_design","run_id":"run_005","phase":"result_review",
  "plan_sha256":plan_sha,"results_sha256":results_sha,
  "matched_control":{"iptm":0.8987,"ptm":0.9316,"complex_plddt":0.9424,"pde":0.3989},
  "outcome":"negative — best cand067 ipTM 0.8618 < control 0.8987",
  "files":[{"path":"trem2_results/"+f,"sha256":sha(ROOT+"/trem2_results/"+f)} for f in sorted(os.listdir(ROOT+"/trem2_results"))],
  "review_questions":[
    "Q1: Are all six bundle files present, non-duplicate, and traceable to accepted/echo-verified prior runs with no invented scores?",
    "Q2: Are matched control vs published catalog values correctly separated, units/scales stated, and deltas computed vs the matched control?",
    "Q3: Are reference edits CDR-local with framework/linker/Cys preserved and domain boundaries stated?",
    "Q4: Is the negative conclusion honestly reported (no forced positive, no experimental-affinity claim)?",
    "Q5: Does the ledger plan/validation cover all required endpoints and is the independent review genuinely post-validation?"]}
json.dump(manifest,open(ROOT+"/review_manifest_run005.json","w"),indent=1)
print("manifest sha",sha(ROOT+"/review_manifest_run005.json"))
print(json.dumps(manifest,indent=1)[:1200])
