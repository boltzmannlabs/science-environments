from sci_tools import terminal
print(terminal("""
echo '=== ledger init help ==='
python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py init --help 2>&1 | sed -n '1,60p'
echo '=== export_tool_catalog help ==='
python3 /home/boltzmann10/.sci/skills/monoclonal-main-execution/scripts/export_tool_catalog.py --help 2>&1 | sed -n '1,60p'
echo '=== session id check ==='
ls -d /home/boltzmann10/.sci/*session* /home/boltzmann10/.sci/state.db 2>/dev/null | sed -n '1,10p'
""")["output"])
