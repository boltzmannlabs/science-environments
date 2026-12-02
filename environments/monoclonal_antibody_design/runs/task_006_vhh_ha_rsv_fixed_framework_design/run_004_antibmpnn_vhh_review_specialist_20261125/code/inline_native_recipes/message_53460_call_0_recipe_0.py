from sci_tools import terminal, read_file
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"

# RSV generation: check what's in RSV_A and RSV_B
out = terminal(f"ls -la {root}/run_001_ppiflow_antibmpnn_boltz2/wfA/generation/RSV_A/ {root}/run_001_ppiflow_antibmpnn_boltz2/wfA/generation/RSV_B/", timeout=30)
print(out["output"][:2500])
print("===== ppiflow_generation.log tail =====")
out = terminal(f"tail -50 {root}/run_001_ppiflow_antibmpnn_boltz2/logs/ppiflow_generation.log", timeout=30)
print(out["output"][:3500])
print("===== ppiflow_rsv.log tail =====")
out = terminal(f"tail -60 {root}/run_001_ppiflow_antibmpnn_boltz2/logs/ppiflow_rsv.log", timeout=30)
print(out["output"][:3500])
