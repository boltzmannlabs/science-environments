from sci_tools import write_file, terminal
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
script = '''import json,sys
sys.path.insert(0,"/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime")
from ledger import Ledger
root="__ROOT__"
l=Ledger(root)
plan=json.load(open(root+"/.execution/plan_full.json"))
wfids={w["id"] for w in plan["workflows"]}
try:
    specs=[l._spec(s,wfids) for s in plan["stages"]]
    print("OK stages",len(specs))
    for s,fp in specs: print(s["id"],s["kind"],fp[:12])
except Exception as e:
    print("ERR",type(e).__name__,str(e))
'''.replace("__ROOT__",root)
write_file("/home/boltzmann10/.sci/cache/scratch/testspec_t6.py",script)
out=terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/testspec_t6.py",timeout=60)
print(out["output"][:2000])
