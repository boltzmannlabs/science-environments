from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# find reconcile def in scheduler.py
S="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/scheduler.py"
print(terminal("grep -n -A60 'def reconcile' %s | head -70"%S)["output"])