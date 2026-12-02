from sci_tools import read_file
sched = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/scheduler.py"
print(read_file(sched, offset=50, limit=45)["content"])