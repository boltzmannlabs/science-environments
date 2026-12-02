from sci_tools import terminal
# Check generation outputs
r = terminal("ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g1_cdr1_antibmpnn/out/ && echo '---G3 OUT---' && ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g3_cdr3_antibmpnn/out/ && echo '---01_PREP---' && ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation/")
print(r["output"])
