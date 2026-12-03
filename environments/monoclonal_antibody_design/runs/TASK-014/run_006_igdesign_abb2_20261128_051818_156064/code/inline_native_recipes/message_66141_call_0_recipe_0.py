from sci_tools import terminal, read_file
import json, hashlib, os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
arts=["antigen_dossier.json","tool_shortlist_scout_v2.json","workflow_portfolio.json","benchmark_protocol.md","preflight_review.json","tool_catalog.json"]
for a in arts:
    p=os.path.join(R,"research",a)
    d=open(p,"rb").read()
    print(a, len(d), hashlib.sha256(d).hexdigest())
print("\n=== native receipt records ===")
for rid in ["sa-0-961325c7","sa-1-b140e119","sa-0-d28d9bf3","sa-2-c2c9101f","sa-0-8b83da6c","sa-0-e9a60d28","sa-0-c960353b"]:
    p="/home/boltzmann10/.sci/subagent-runs/%s.json"%rid
    if os.path.exists(p):
        d=json.load(open(p))
        print(rid, "FOUND", d.get("status"), d.get("specialist"), str(d.get("finished_at",d.get("created_at",""))))
    else: print(rid,"MISSING")
print("\n=== benchmark protocol ===")
print(read_file(R+"/research/benchmark_protocol.md")["content"][:22000])