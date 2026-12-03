from sci_tools import terminal
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
out = terminal(f'''{PY} - <<'PYEOF'
import json,sys
sys.path.insert(0,"/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime")
from ledger import Ledger
l=Ledger("{root}")
plan=json.load(open("{root}/.execution/plan_full.json"))
try:
    specs=[l._spec(s,{w['id'] for w in plan['workflows']}) for s in plan['stages']]
    print('OK stages',len(specs))
except Exception as e:
    print('ERR',type(e).__name__,str(e))
PYEOF
''', timeout=60)
print(out["output"][:2000])
