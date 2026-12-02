from sci_tools import read_file

# Read the workflow portfolio (the approved plan) to import into the ledger
d = read_file("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/research/workflow_portfolio.md", limit=2000)
print(d["content"][:18000])
