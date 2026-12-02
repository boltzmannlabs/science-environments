import json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/research/"
for f in ["antigen_researcher_leaf.json","tool_scout_leaf.json","workflow_scientist_leaf.json","benchmark_analyst_leaf.json","evidence_reviewer_leaf.json"]:
    d=json.load(open(RUN+f))
    rc=json.load(open(RUN+f.replace(".json",".receipt.json")))
    print(f, "| keys:", [k for k in ["run_id","native_run_id","phase","worker","status"] if k in d], "| receipt keys:", list(rc.keys()))
    print("  receipt:", {k:v for k,v in rc.items() if "run" in k.lower() or "worker" in k.lower()})
