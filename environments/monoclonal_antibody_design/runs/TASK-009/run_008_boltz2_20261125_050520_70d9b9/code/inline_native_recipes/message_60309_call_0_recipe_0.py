from sci_tools import read_file, search_files
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py"
r=read_file(p, offset=1, limit=400)
print(r["content"])
