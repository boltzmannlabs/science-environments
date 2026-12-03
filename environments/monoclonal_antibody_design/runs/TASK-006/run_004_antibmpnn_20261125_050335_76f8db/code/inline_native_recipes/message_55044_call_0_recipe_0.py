from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
out = terminal(f"/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/extract_hum_t6.py", timeout=120)
print(out["output"][:1000])
