import json
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
d=json.load(open(root+"/research/research_handoff_run005.json"))
print("KEYS",list(d.keys()))
for k in ["schema_version","task_id","run_id","phase","worker","status","scientific_execution_performed","native_run_id","parent_native_run_id","next_action"]:
    print(k,"=",d.get(k))
print("findings#",len(d.get("findings",[])))
print("artifacts:")
for a in d.get("artifacts",[]): print("  ",a.get("path","").split("/")[-1],a.get("sha256","")[:12])
print("child_returns:")
for c in d.get("child_returns",[]): print("  ",c)
print("blockers:",json.dumps(d.get("blockers",[]))[:1200])
