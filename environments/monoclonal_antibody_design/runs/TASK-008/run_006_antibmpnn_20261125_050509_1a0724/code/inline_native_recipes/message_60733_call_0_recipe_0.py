from pathlib import Path
import json
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
# check for analyst findings file anywhere in task root or MONOCLONAL_SUBAGENT task8 dirs
import subprocess
o=subprocess.run(['grep','-rIl','monoclonal-benchmark-analyst',str(TASK)],capture_output=True,text=True)
print("files mentioning benchmark analyst:")
print(o.stdout[:2000])
# native benchmark result summary
d=Path('/home/boltzmann10/.sci/subagent-runs')
j=json.loads((d/'sa-2-936788c5.json').read_text())
print("\n=== benchmark analyst native summary (first 1800) ===")
print(j['result']['summary'][:1800])
