from sci_tools import terminal
# Check ledger runtime help and current state
r = terminal("LEDGER=/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py; ls -la $LEDGER && echo '---HELP---' && python3 $LEDGER --help 2>&1 | head -60")
print(r["output"][:6000])
