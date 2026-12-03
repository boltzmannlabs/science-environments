from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
{LED} reconcile 2>&1 | head -5
echo '=== stage after reconcile ==='
/home/boltzmann10/anaconda3/bin/python -c "
import sqlite3,json;db=sqlite3.connect('{ROOT}/.execution/ledger.sqlite3');r=db.execute(\\\"select state from stages where id='W1_S4_package'\\\").fetchone();print(r)"
""", timeout=30)
print(r["output"][:3000])
