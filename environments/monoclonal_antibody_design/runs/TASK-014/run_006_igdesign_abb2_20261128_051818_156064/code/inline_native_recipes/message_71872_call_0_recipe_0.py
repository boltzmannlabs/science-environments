from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
print(terminal("python3 %s replace-stage --help"%L)["output"][:2000])
print(terminal("python3 %s invalidate --help"%L)["output"][:1500])