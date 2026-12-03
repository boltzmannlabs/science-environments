from pathlib import Path
p=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/monitor/run_tick_final.py')
p.write_text("""import sys, json
CFG='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task12_subagent/controller.json'
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
res=controller.tick(CFG, read_only=False)
print(json.dumps({k:res.get(k) for k in ('action','checked_at','completion')},indent=2))
""")
import subprocess
r=subprocess.run(['python3',str(p)],capture_output=True,text=True)
print(r.stdout.strip(),r.stderr.strip()[:300])
cfg=json.loads(Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task12_subagent/controller.json').read_text())
print('controller enabled after tick:',cfg['enabled'])
