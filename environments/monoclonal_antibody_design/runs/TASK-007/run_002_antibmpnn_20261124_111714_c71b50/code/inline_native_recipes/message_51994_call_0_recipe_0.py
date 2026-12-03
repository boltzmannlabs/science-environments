task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
prep = f"{task_dir}/run_001_huj3_cdr_fixed_framework_design/01_preparation"
parent = "EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS"
with open(f"{prep}/parent.fasta", "w") as f:
    f.write(">huJ3parent|protein\n" + parent + "\n")
print(open(f"{prep}/parent.fasta").read())
