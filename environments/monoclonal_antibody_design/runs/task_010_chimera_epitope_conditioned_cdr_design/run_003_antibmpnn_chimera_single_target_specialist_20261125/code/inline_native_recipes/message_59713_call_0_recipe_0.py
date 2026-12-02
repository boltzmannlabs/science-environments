from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
CFG="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task10_subagent/controller.json"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
# Read-only controller closure via its own functions (config disabled -> tick short-circuits, so call functions directly)
r=terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sys, json, sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
sys.path.insert(0,'/home/boltzmann10/Agent-Scientist')
import controller
from ledger import Ledger
cfg=json.load(open('{CFG}'))
root=Path(cfg['task_root']); home=Path(cfg['home']); target=cfg['target']
ledger=Ledger(root).status()
with sqlite3.connect('file:'+str(home)+'/state.db?mode=ro',uri=True) as db:
    routes=controller.routing(db, home, target)
print('SCIENTIFIC_LEDGER_COMPLETE:', ledger['completion']['complete'], ledger['completion']['reasons'])
print('NATIVE_CONTROLLER_CLOSURE:', controller.closure(ledger, routes))
print('controller enabled:', cfg['enabled'])
PY
""", timeout=60)
print(r["output"])
