from sci_tools import terminal, read_file
pins="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task14_subagent/input_pins.json"
import json, hashlib
p=json.loads(read_file(pins)["content"].split("|",1)[0] if False else open(pins).read())
for k,v in p.items():
    data=open(v["path"],"rb").read()
    h=hashlib.sha256(data).hexdigest()
    print(k, "MATCH" if h==v["sha256"] and len(data)==v["bytes"] else "DRIFT", h, len(data))
r="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print("\n=== run tree ===")
print(terminal("find %s -maxdepth 4 -printf '%%y %%p %%s\\n' | sort | head -200"%r)["output"])
print("\n=== git status ===")
print(terminal("git -C %s status --porcelain=v1 | head -80"%r)["output"])
print("\n=== snapshot dir ===")
print(terminal("find /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task14_subagent -maxdepth 3 -type f -printf '%%p %%s\\n' | sort | head -80")["output"])