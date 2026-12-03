import json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
src=RUN+"/research/antigen_researcher_leaf.json"
d=json.load(open(src))
print("worker:",d["worker"],"run_id:",d["run_id"],"phase:",d["phase"],"status:",d["status"])
print("findings:",len(d["findings"]),"artifacts:",d.get("artifacts"))
# add authentic native id reported by coordinator, at reasonable position after run_id
d2={}
for k,v in d.items():
    d2[k]=v
    if k=="run_id": d2["native_run_id"]="sa-0-047f085e"
json.dump(d2,open(RUN+"/research/antigen_researcher_leaf.import.json","w"),indent=2)
print("import copy written with native_run_id sa-0-047f085e; findings unchanged:",[x["finding_id"] for x in d2["findings"]])
