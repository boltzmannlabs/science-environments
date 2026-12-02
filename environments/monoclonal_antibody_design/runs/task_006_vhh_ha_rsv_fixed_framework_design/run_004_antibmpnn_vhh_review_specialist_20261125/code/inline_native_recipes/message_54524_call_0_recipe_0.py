from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
out = terminal(f"/home/boltzmann10/anaconda3/bin/python {run}/evaluation/rebuild_antibmpnn_structures.py", timeout=120)
print(out["output"][:2000])
# Test PRODIGY on rebuilt
out = terminal(f"/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy -q {run}/evaluation/structures/assessment/antibmpnn_00_on_HA.pdb --selection A B", timeout=60)
print("PRODIGY test:", out["output"][:1000])
