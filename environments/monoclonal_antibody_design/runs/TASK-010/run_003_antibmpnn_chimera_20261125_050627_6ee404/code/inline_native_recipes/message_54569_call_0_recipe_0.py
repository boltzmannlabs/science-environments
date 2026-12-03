from sci_tools import terminal
r = terminal("sed -n '500,560p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py; echo '=== CLI evidence arg ==='; grep -n \"'validate'\\|args.evidence\\|add_parser('validate'\" /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py | head -20; echo '=== tail cli ==='; tail -60 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py", timeout=30)
print(r["output"][:5000])
