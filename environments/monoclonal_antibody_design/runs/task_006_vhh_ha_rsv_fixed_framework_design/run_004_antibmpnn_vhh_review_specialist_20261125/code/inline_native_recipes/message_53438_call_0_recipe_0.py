from sci_tools import terminal, read_file

# Read state/progress docs and run_001 details to understand what's actually been done
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
out = terminal(f"find {root}/run_001_ppiflow_antibmpnn_boltz2 -maxdepth 3 -type d | sort && echo === && find {root}/run_001_ppiflow_antibmpnn_boltz2 -maxdepth 2 -name 'STATE*' -o -maxdepth 2 -name '*.md' | sort", timeout=60)
print(out["output"][:5000])
