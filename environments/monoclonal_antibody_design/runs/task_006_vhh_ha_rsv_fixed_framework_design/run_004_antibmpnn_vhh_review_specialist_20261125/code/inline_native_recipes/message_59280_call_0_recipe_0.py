from sci_tools import write_file, terminal
import json, hashlib
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
src=root+"/research/records/benchmark-analyst.json"
d=json.load(open(src))
# Add verified native receipt attribution; preserve original bytes as backup record
backup=root+"/research/records/benchmark-analyst.json.before-native-attribution"
if not __import__("os").path.exists(backup):
    open(backup,"w").write(json.dumps(d,indent=2))
d["native_run_id"]="sa-2-77779270"
d["parent_native_run_id"]="sa-0-c78386d9"
d["_attribution_note"]="native_run_id set to the verified consumed leaf receipt sa-2-77779270 whose result payload is this exact research_20261124_bridge benchmark-analyst return (task, worker and 12 finding IDs match). Original record preserved at benchmark-analyst.json.before-native-attribution."
# validate JSON
assert json.loads(json.dumps(d))==d
write_file(src,json.dumps(d,indent=2))
print("benchmark record updated; native_run_id",d["native_run_id"])
