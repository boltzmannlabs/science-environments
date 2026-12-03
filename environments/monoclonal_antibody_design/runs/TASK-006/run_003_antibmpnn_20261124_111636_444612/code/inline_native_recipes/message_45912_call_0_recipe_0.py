import json
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/research/tool_catalog.main_session.json"
d=json.load(open(p))
def walk(o, depth=0):
    if isinstance(o, dict):
        if "name" in o and isinstance(o.get("name"), str):
            print(" -", o["name"])
        for v in o.values(): walk(v, depth+1)
    elif isinstance(o, list):
        for v in o: walk(v, depth+1)
walk(d)
