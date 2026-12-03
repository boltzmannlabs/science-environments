from sci_tools import terminal, read_file
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
run = f"{root}/run_001_ppiflow_antibmpnn_boltz2"

# Check AntibMPNN result sequences
d = read_file(f"{run}/wfB/antibmpnn_platform/extracted/antibmpnn_results.csv", limit=30)
print("===== antibmpnn_results.csv =====")
print(d["content"][:3500])
print()
# Check shared prep
for f in ["position_map.json", "parent_cdr_lengths.json", "prep_declarations.json"]:
    d = read_file(f"{run}/shared/prep/{f}", limit=60)
    print(f"===== {f} =====")
    print(d["content"][:2500])
    print()
