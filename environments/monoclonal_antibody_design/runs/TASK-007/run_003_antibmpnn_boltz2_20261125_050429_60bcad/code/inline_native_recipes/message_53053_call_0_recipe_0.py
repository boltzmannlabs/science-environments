from sci_tools import terminal
# Check generation log and what's actually in the generation output dirs
r = terminal("tail -50 /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/logs/generation.log && echo '---G1 OUT FILES---' && find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/ -type f | head -30")
print(r["output"])
