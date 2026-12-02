# sibling task_001 used >C|protein style single-char chain ids. The KeyError 'huJ3p' likely comes from 
# a length limit or msa id generation. Use single-char chain id 'A' like proven siblings.
task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
p = f"{task_dir}/run_001_huj3_cdr_fixed_framework_design/01_preparation/parent.fasta"
parent = "EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS"
open(p, "w").write(">A|protein\n" + parent + "\n")
print(open(p).read())
