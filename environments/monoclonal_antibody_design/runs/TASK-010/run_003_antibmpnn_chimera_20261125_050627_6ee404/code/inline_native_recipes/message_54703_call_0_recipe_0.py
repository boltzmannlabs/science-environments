from sci_tools import terminal
r = terminal("grep -n 'def record_job\\|def reconcile\\|JOB_STATES' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/scheduler.py | head -20; echo ===; sed -n '/def record_job/,/^    def /p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py | head -45", timeout=30)
print(r["output"][:3000])
