from sci_tools import terminal
# All three generation runs succeeded! Let me verify the outputs
r = terminal("ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g1_cdr1_antibmpnn/seqs/ && echo '---G3---' && ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g3_cdr3_antibmpnn/seqs/ && echo '---G2---' && ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g2_cdr3_pmpnn/seqs/")
print(r["output"])
