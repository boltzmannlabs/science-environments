from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
# Check ready after scripts exist; scheduling W1_S4 (cpu only, no gpu)
r = terminal(f"""
{LED} reconcile 2>&1 | head -2
{LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;print([x['id'] for x in json.load(sys.stdin)])"
echo '=== free mem ==='; free -m | sed -n '2p'
""", timeout=30)
print(r["output"])
