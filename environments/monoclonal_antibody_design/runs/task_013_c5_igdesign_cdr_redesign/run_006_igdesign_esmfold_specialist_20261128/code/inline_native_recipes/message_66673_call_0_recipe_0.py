from sci_tools import search_files
r=search_files(pattern="ag_crop_json", target="content", path="/home/boltzmann10/MONOCLONAL_SUBAGENT", file_glob="*.py", limit=40)
print(r)
r2=search_files(pattern="ag_crop_json", target="content", path="/home/boltzmann10/new_agent_scienece_env", file_glob="*.py", limit=40)
print(r2)
