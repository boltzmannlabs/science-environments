from sci_tools import read_file
import json

# Read checkpoint and task state
for path in [
    "/home/boltzmann10/MONOCLONAL_SUBAGENT/discoveryrsi_resume_20261125T050234Z/task6_subagent/checkpoint.json",
    "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_006_vhh_ha_rsv_fixed_framework_design.md",
]:
    d = read_file(path)
    print(f"===== {path} =====")
    print(d["content"])
    print()
