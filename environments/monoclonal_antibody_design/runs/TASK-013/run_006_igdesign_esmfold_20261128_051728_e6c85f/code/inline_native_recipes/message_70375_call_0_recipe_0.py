import json
# Prepare exact canonical findings for the reaffirmation assignment: corrected literal fields from native envelope
D="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13"
env=json.load(open(D+"/actual-native-return.json")); canon=json.loads(env["summary"])
out={"task_id":canon["task_id"],"run_id":canon["run_id"],"worker":"antigen-researcher-v2",
     "findings":canon["findings"],"artifacts":canon["artifacts"],"blockers":canon["blockers"],"next_action":canon["next_action"],
     "source_native_envelope":D+"/actual-native-return.json"}
json.dump(out,open(D+"/antigen_reaffirmation_source.json","w"),indent=2)
print("findings:",len(canon["findings"]))
for f in canon["findings"]:
    print(f["finding_id"],"owner:",f.get("owner"),"severity:",f.get("severity"),"next_action:",bool(f.get("next_action")))
print("source written for reaffirmation assignment")
