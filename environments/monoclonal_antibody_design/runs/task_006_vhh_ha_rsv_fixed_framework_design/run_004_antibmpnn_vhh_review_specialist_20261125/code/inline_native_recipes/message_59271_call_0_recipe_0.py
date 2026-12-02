from sci_tools import read_file, write_file
# read current benchmark record to build corrected version
d=read_file("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/research/records/benchmark-analyst.json")
print(d["content"][:600])
print("... total lines",d["total_lines"])
