# Progress: chain-id format fixed; now needs explicit empty MSA (single-sequence mode) via third header field 'empty'
task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
p = f"{task_dir}/run_001_huj3_cdr_fixed_framework_design/01_preparation/parent.fasta"
parent = "EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS"
open(p, "w").write(">A|protein|empty\n" + parent + "\n")
print(open(p).read())
