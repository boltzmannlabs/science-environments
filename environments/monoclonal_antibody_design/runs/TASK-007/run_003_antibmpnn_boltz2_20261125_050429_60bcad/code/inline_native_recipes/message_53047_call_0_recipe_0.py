from sci_tools import terminal
# Check what's in the generation subdirectories and logs
r = terminal("ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g1_cdr1_antibmpnn/ && echo '---G2---' && ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g2_cdr3_pmpnn/ && echo '---G3---' && ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g3_cdr3_antibmpnn/")
print(r["output"])
