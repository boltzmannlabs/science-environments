from pathlib import Path
import json
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
p=TASK/'research/scout_tool_review.json'
js=json.loads(p.read_text())
print(json.dumps(js,indent=1)[:6000])
