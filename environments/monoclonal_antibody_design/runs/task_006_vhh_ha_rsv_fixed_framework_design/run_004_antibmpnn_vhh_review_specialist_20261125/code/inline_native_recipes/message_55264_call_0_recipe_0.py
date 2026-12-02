from sci_tools import write_file, terminal
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
script = '''import json,sys
sys.path.insert(0,"/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime")
from ledger import Ledger
root="__ROOT__"
l=Ledger(root)
plan=json.load(open(root+"/.execution/plan_full.json"))
plan["workflows"]=[w for w in plan["workflows"] if any(s["workflow"]==w["id"] for s in plan["stages"])]
json.dump(plan,open(root+"/.execution/plan_full.json","w"),indent=2)
print("workflows",[w["id"] for w in plan["workflows"]])
'''.replace("__ROOT__",root)
write_file("/home/boltzmann10/.sci/cache/scratch/fixwf_t6.py",script)
terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/fixwf_t6.py",timeout=60)
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
out = terminal(f'{PY} {LDG} --root {root} import-plan --file {root}/.execution/plan_full.json', timeout=120)
print("IMPORT:", out["output"][:2000])
