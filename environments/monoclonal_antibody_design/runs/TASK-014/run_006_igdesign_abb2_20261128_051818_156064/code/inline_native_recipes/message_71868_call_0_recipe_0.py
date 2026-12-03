from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
o=terminal("grep -n 'def cmd_reconcile\\|def cmd_\\|reconcile(' %s | head -40"%L)
print(o["output"])
print(terminal("grep -n -A60 \"cmd == 'reconcile'\\|args.command == 'reconcile'\" %s | head -70"%L)["output"])