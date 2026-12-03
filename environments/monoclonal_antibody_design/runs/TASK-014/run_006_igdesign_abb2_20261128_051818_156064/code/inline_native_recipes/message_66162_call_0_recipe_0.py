from sci_tools import terminal
import json, os, hashlib
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
pathtype={"antigen-researcher-v2":"antigen_dossier.json","antibody-tool-scout-v2":"tool_shortlist_scout_v2.json","antibody-workflow-scientist-v2":"workflow_portfolio.json","monoclonal-benchmark-analyst":"benchmark_protocol.md","monoclonal-evidence-reviewer-v2":"preflight_review.json"}
for rid,path in zip(["sa-0-961325c7","sa-1-b140e119","sa-0-d28d9bf3","sa-2-c2c9101f","sa-0-8b83da6c"],pathtype.values()):
    d=json.load(open("/home/boltzmann10/.sci/subagent-runs/%s.json"%rid))
    s=json.loads(d["result"]["summary"])
    payload={"schema_version":"2.0","task_id":s["task_id"],"run_id":s["run_id"],"native_run_id":rid,"phase":s.get("phase","research"),"worker":s["worker"],"status":"completed","scientific_execution_performed":False,"findings":s["findings"],"artifacts":[{"path":"research/"+path,"sha256":hashlib.sha256(open(os.path.join(R,"research",path),"rb").read()).hexdigest()}],"blockers":s.get("blockers",[]),"next_action":"MAIN imports plan and executes selected workflows"}
    p=os.path.join(R,"research","return_%s.json"%s["worker"])
    json.dump(payload,open(p,"w"),indent=1)
    print("IMPORT", s["worker"], s["task_id"], s["run_id"], rid, len(s["findings"]),"findings")
    print(terminal("python3 %s --root %s import-return --file %s"%(L,R,p))["output"][:600])