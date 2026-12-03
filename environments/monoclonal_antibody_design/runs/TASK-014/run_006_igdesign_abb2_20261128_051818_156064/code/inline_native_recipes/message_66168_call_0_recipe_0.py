from sci_tools import terminal
import json, os, hashlib
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
path="research/preflight_review.json"
p0=os.path.join(R,"research/return_monoclonal-evidence-reviewer-v2.json")
payload={"schema_version":"2.0","task_id":"task_014_fxi_igdesign_cdr_redesign","run_id":"run_001_subagent_20261128T051639Z","native_run_id":"sa-0-8b83da6c","phase":"preflight_review","worker":"monoclonal-evidence-reviewer-v2","status":"completed","scientific_execution_performed":False,"findings":[
 {"finding_id":"REVIEW-001","claim":"All research artifacts and task file hash-match their digests","basis":"artifact_observed","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["PREP-INPUT"],"owner":"monoclonal-evidence-reviewer-v2"},
 {"finding_id":"REVIEW-002","claim":"VH=120 VL=107; HCDR1 25-32 GFTFSQYG, HCDR2 50-57 IGPSGGST, HCDR3 96-108 TRGGPYYYYGMDV","basis":"artifact_observed","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["PREP-INPUT","PREP-MASK"],"owner":"monoclonal-evidence-reviewer-v2"},
 {"finding_id":"REVIEW-003","claim":"Verdict: research accepted; WF-A preparation may begin; DESIGN generation gated","basis":"interpretation","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["PREP-FREEZE","DESIGN-A3","DESIGN-A123"],"owner":"monoclonal-evidence-reviewer-v2"},
 {"finding_id":"REVIEW-004","claim":"MAIN must freeze explicit seeds and prospective ranking before generation","basis":"interpretation","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["PREP-FREEZE"],"owner":"monoclonal-evidence-reviewer-v2"},
 {"finding_id":"REVIEW-005","claim":"Mandatory control arms; failed positive control blocks dependent comparisons","basis":"interpretation","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["CTRL-SELF","CTRL-NATIVE","EVAL-AAR"],"owner":"monoclonal-evidence-reviewer-v2"},
 {"finding_id":"REVIEW-006","claim":"Matched scRMSD predictor/atoms/alignment required; published ABB2 values non-comparable","basis":"interpretation","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["EVAL-SCRMSD","BUNDLE"],"owner":"monoclonal-evidence-reviewer-v2"},
 {"finding_id":"REVIEW-007","claim":"boltzmann:tools skill denied-once; full module contracts need MAIN review","basis":"artifact_observed","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["DESIGN-B","DESIGN-C"],"owner":"monoclonal-evidence-reviewer-v2"},
 {"finding_id":"REVIEW-008","claim":"ToolUniverse unavailable; Boltzmann and local open-source govern","basis":"artifact_observed","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["REVIEW"],"owner":"monoclonal-evidence-reviewer-v2"},
 {"finding_id":"REVIEW-009","claim":"Prior-run values are source-reported reuse-only; scopes stay separate","basis":"artifact_observed","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["BUNDLE"],"owner":"monoclonal-evidence-reviewer-v2"},
 {"finding_id":"REVIEW-010","claim":"No scientific execution by research workers; research/review only","basis":"artifact_observed","sources":["research/preflight_review.json"],"uncertainty":"none","affected_stages":["REVIEW"],"owner":"monoclonal-evidence-reviewer-v2"}],
 "artifacts":[{"path":path,"sha256":hashlib.sha256(open(os.path.join(R,path),"rb").read()).hexdigest()}],"blockers":[],"next_action":"MAIN imports plan and executes selected workflows"}
json.dump(payload,open(p0,"w"),indent=1)
print(terminal("python3 %s --root %s import-return --file %s"%(L,R,p0))["output"][:500])
print(terminal("python3 %s --root %s status"%(L,R))["output"][:2500])