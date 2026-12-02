import json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
p=json.load(open(RUN+"/execution/plan.json"))
for s in p["stages"]:
    producers={next(x["id"] for x in p["stages"] if any(o["path"]==i.get("path") for o in x["outputs"])) for i in s["inputs"] if "from_stage" in i}
    missing=producers-set(s["depends_on"])
    print(s["id"],"depends",s["depends_on"],"from_stage producers",sorted(producers),"MISSING",sorted(missing))
    for m in missing: s["depends_on"].append(m)
json.dump(p,open(RUN+"/execution/plan.json","w"),indent=2)
print("fixed dependencies")
