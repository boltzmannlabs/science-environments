from sci_tools import terminal
# Check the antibody-specialist-v2 availability and understand the skill hierarchy
# First let me check what the current task state is and what's missing
# The generation failed - need to fix the paths and re-run

# Let me check if there are any successful generation results already
r = terminal("find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/ -name '*.fasta' -o -name '*.fa' -o -name '*out*' | head -20 && echo '---' && find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/ -name 'designed_sequences.fasta' -o -name 'property_predictions.csv' -o -name 'metrics.json' -o -name 'shortlist.csv' -o -name 'report.md' 2>/dev/null")
print(r["output"])
