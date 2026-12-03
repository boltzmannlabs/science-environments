from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
out = terminal(f"/home/boltzmann10/anaconda3/bin/python {run}/evaluation/build_candidates.py", timeout=180)
print(out["output"][:5000])
print("STDERR/EXIT:", out.get("exit_code"))
