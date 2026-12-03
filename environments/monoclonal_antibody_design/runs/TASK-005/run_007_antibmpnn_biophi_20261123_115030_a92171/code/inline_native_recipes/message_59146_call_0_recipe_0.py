from sci_tools import read_file
ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
d = read_file(ledger, offset=1, limit=330)
print(d["content"])