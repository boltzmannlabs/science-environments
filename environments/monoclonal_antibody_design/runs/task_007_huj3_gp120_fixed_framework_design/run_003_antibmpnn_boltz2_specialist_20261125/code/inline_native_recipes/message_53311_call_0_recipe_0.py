from sci_tools import terminal
# Check the freeze gate and the parent model
r = terminal("cat /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation/freeze_gate.json && echo '---PARENT FASTA---' && cat /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation/parent.fasta")
print(r["output"])
