from sci_tools import terminal
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign"
r=terminal(f"cd {root} && pwd && git status --short --branch 2>/dev/null; echo '--- TREE ---'; find {root} -maxdepth 4 -type f | sort | sed -n '1,200p'")
print(r["output"])
