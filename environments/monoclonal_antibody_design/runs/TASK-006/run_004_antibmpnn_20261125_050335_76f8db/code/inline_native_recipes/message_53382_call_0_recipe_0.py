from sci_tools import read_file
d = read_file("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/research/workflow_portfolio.md", offset=160, limit=400)
print(d["content"][:18000])
