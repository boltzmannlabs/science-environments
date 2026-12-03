from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
print(terminal("grep -n -A45 'def validate' %s | head -60"%L)["output"])
print(terminal("grep -n -A35 'def reconcile' %s | head -50"%L)["output"])