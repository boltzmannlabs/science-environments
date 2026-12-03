from sci_tools import read_file, terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"

for f in ["run_ppiflow_generation.sh", "run_ppiflow_rsv_only.sh", "prep_ppiflow_inputs.py", "relabel_rsv_antigens.py"]:
    d = read_file(f"{run}/code/{f}", limit=200)
    print(f"===== {f} =====")
    print(d["content"][:6000])
    print()
