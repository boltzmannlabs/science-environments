from sci_tools import read_file
d = read_file("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/evaluation/assemble_bundle.py", offset=1, limit=120)
print(d["content"][:9000])
