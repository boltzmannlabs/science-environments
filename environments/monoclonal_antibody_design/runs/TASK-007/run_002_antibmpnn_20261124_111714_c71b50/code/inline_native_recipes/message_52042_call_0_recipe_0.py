# KeyError 'huJ3p' — the fasta record id got truncated at first space? No: SeqIO id stops at first whitespace.
# 'huJ3parent|protein' has no space... but KeyError says 'huJ3p'?? The id used in chain lookup is 'huJ3p'?
# Hmm — maybe the file still had trailing content? Let me check the CURRENT file bytes.
task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
p = f"{task_dir}/run_001_huj3_cdr_fixed_framework_design/01_preparation/parent.fasta"
data = open(p, "rb").read()
print(repr(data[:120]))
