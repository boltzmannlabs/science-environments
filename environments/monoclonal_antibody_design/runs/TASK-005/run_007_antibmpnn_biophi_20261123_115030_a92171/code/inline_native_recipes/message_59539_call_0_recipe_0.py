from sci_tools import read_file
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/test_runtime.py"
print(read_file(p, offset=340, limit=120)["content"])