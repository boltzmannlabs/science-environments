from sci_tools import terminal
import re
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
o=terminal("grep -n 'missing required_endpoints\\|def import_plan\\|stage missing\\|required_endpoints' %s | head -40"%L)
print(o["output"])