from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
print(terminal("grep -n -B4 -A12 'finding needs evidence' %s"%L)["output"])