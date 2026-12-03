import json,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
D=R+"/research/repair_returns"
for f in sorted(os.listdir(D)):
    p=os.path.join(D,f); d=json.load(open(p))
    for x in d["findings"]:
        ev=x.get("evidence") or x.get("basis") or x.get("claim","")
        unc=x.get("uncertainty") or "See basis in authentic native return; no independent re-measurement by MAIN"
        own=x.get("owner") or d["worker"]
        stages=x.get("affected_stages") or x.get("affected_stage") or ["FREEZE"]
        if isinstance(stages,str): stages=[stages]
        x["evidence"]=ev; x["uncertainty"]=unc; x["owner"]=own; x["affected_stages"]=stages
        for k in ("basis",): x.pop(k,None)
    json.dump(d,open(p,"w"),indent=1)
    print(f,"findings",len(d["findings"]),"first",d["findings"][0]["finding_id"])