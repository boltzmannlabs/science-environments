from sci_tools import terminal
import json, hashlib
CFG="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task10_subagent/controller.json"
d=json.load(open(CFG))
print("enabled:",d.get("enabled"))
print("keys:",list(d.keys()))
# controller self-disables on verified_complete (as Task7 did). Check state file too
STATE="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/monitor/controller-state.json"
s=json.load(open(STATE))
print("state keys:",list(s.keys()))
print("verified_complete:",s.get("verified_complete"),"last completion:",s.get("completion"))
