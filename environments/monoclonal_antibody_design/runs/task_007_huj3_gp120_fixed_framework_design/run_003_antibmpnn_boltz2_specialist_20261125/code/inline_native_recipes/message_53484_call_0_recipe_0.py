from sci_tools import terminal
# The issue is that the chain_id_jsonl and fixed_positions_jsonl use the PDB filename as key
# but the actual PDB file is 'frozen_parent_model.pdb' and the script uses 'frozen_parent_model' as the name
# Let me check the jsonl files
r = terminal("cat /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation/g1_cdr1_chain_id.jsonl && echo '---' && cat /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation/g1_cdr1_fixed_positions.jsonl")
print(r["output"])
