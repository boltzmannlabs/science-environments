from sci_tools import read_file, terminal
base = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
ref = f"{base}/benchmark/monoclonal_antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/reference.md"
d = read_file(ref, limit=500)
print("===== reference.md (len lines) =====", d["total_lines"])
print(d["content"][:26000])
