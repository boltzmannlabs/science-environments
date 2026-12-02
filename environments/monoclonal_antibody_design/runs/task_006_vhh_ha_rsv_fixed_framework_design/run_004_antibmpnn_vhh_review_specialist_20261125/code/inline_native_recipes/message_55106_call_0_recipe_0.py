from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
lock="/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock"
out = terminal(f"flock -n {lock} -c '/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/parent_rsv_t6.py'", timeout=120)
print(out["output"][:1000])
# reparse prodigy
out = terminal(f"/home/boltzmann10/anaconda3/bin/python {run}/evaluation/parse_prodigy.py", timeout=120)
print(out["output"][:1000])
# rerun bundle
out = terminal(f"/home/boltzmann10/anaconda3/bin/python {run}/evaluation/assemble_bundle.py", timeout=120)
print(out["output"][:3000])
