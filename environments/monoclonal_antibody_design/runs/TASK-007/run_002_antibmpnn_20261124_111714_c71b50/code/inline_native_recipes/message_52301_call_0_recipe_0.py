# Drop --file_ending from all three commands (not supported by these runners)
p = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/run_generation.sh"
txt = open(p).read()
txt = txt.replace(" \\\n  --file_ending \".fasta\" >> \"$LOG\" 2>&1", " >> \"$LOG\" 2>&1")
open(p, "w").write(txt)
print(txt[-1500:])
