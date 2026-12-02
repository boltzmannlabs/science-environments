import json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/research/"
for f in ["workflow_scientist_leaf.json","evidence_reviewer_leaf.json","tool_scout_leaf.json"]:
    d=json.load(open(RUN+f))
    print("="*30, f, "="*30)
    print("keys:", list(d.keys()))
    for k in ["run_id","native_run_id","phase","status","scientific_execution_performed"]:
        if k in d: print(k,":",d[k])
    # print findings compact
    fs=d.get("findings",[])
    print("num findings:", len(fs))
    for x in fs:
        print(" -", x.get("finding_id"), "|", str(x.get("claim",""))[:150], "| owner:", x.get("owner"), "| stages:", x.get("affected_stages"))
