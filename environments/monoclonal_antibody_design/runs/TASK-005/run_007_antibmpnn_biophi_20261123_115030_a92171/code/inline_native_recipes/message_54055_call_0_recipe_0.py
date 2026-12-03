from sci_tools import read_file
ctrl = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py"
d = read_file(ctrl, offset=1, limit=210)
print(d["content"])