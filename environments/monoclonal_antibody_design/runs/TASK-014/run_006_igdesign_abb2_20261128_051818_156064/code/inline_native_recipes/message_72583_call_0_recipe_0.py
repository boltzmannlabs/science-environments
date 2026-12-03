import json,os,hashlib,re
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
works={"antigen-researcher-v2":"antigen_researcher_record.json","antibody-tool-scout-v2":"tool_scout_record.json","antibody-workflow-scientist-v2":"workflow_scientist_record.json","monoclonal-benchmark-analyst":"benchmark_analyst_record.json","monoclonal-evidence-reviewer-v2":"evidence_reviewer_record.json"}
for w,f in works.items():
    d=json.load(open(N+"/research/"+f))
    print("\n",w,"keys",list(d.keys()))
    print("native",d.get("native_run_id"),"phase",d.get("phase"),"status",d.get("status"),"exec",d.get("scientific_execution_performed"))
    print("findings",len(d.get("findings",[])),"first",d.get("findings",[{}])[0].get("finding_id"))
    print("artifacts",d.get("artifacts")[:2] if isinstance(d.get("artifacts"),list) else d.get("artifacts"))