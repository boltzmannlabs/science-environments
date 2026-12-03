from sci_tools import read_file

# Check the state of each generation
for path in [
    "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/wfA/generation_inputs/generation_inputs_manifest.json",
    "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/wfA/generation/HA/sample_metrics.csv",
    "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/wfA/generation/RSV_A/sample_metrics.csv",
    "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/wfB/antibmpnn_platform/extracted/run_manifest.json",
]:
    try:
        d = read_file(path, limit=80)
        print(f"===== {path.split('/')[-1]} =====")
        print(d["content"][:3000])
        print()
    except Exception as e:
        print(f"===== {path} ===== ERROR {e}")
