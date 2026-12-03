from sci_tools import read_file
ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
print(read_file(ledger, offset=630, limit=60)["content"])