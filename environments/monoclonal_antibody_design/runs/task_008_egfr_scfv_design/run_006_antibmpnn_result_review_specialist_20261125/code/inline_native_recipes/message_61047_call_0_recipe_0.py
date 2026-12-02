from sci_tools import terminal
# find how monitor invokes controller routing/closure
import subprocess
o=terminal("grep -rln 'controller.closure\\|routing(' /home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design /home/boltzmann10/MONOCLONAL_SUBAGENT --include='*.py' 2>/dev/null | head -20")
print(o['output'])
# controller config full
import json
cc=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task8_subagent/controller.json'))
print(json.dumps(cc,indent=1)[:3000])
