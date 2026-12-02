from sci_tools import terminal
r=terminal("sed -n '/def import_plan/,/^    def /p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py | head -70; echo '=== import_return ==='; sed -n '/def import_return/,/^    def /p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py | head -80", timeout=30)
print(r["output"][:6000])
