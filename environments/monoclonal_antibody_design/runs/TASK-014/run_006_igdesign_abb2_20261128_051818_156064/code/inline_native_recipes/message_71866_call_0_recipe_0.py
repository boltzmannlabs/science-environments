from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
print(terminal("grep -n -A50 'def reconcile' %s | head -60"%L)["output"])
print(terminal("grep -n \"'local'\" %s | head -30"%L)["output"])