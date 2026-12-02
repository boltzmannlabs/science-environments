import json, subprocess, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
# Get authoritative plan/results hashes from check-complete
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"check-complete"],capture_output=True,text=True)
c=json.loads(r.stdout)
print("before review:",c["reasons"],"plan",c["plan_sha256"],"results",c["results_sha256"])
plan_sha=c["plan_sha256"]; results_sha=c["results_sha256"]
# Review receipt: verdict accept_with_notes, reviewer report artifact
review={
 "worker":"monoclonal-evidence-reviewer-v2","run_id":"sa-0-730aa776","native_run_id":"sa-0-730aa776",
 "phase":"result_review","verdict":"accept_with_notes","plan_sha256":plan_sha,"results_sha256":results_sha,
 "unresolved_required":[],
 "artifacts":[{"path":"result_review/reviewer_research_return.json","sha256":sha(ROOT+"/result_review/reviewer_research_return.json")},
              {"path":"result_review/preflight_readiness_report.md","sha256":sha(ROOT+"/result_review/preflight_readiness_report.md")}]}
json.dump(review,open(ROOT+"/execution/review_receipt.json","w"),indent=1)
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"record-review","--file",ROOT+"/execution/review_receipt.json"],capture_output=True,text=True)
print("record-review rc",r.returncode,r.stdout.strip(),r.stderr[:300])
# check-complete
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"check-complete"],capture_output=True,text=True)
print("after review:",r.stdout.strip())
