from sci_tools import terminal
# Check what's in the generation out dirs (they seem empty) and the logs
r = terminal("ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g1_cdr1_antibmpnn/out/ && echo '---' && ls /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/logs/ && echo '---RUN_GEN---' && cat /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/run_generation.sh")
print(r["output"])
