# Boltz fasta header needs 'name|chain_id' format. Fix header to 'huJ3parent|A' style.
task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
prep = f"{task_dir}/run_001_huj3_cdr_fixed_framework_design/01_preparation"
parent = "EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS"
with open(f"{prep}/parent.fasta", "w") as f:
    f.write(">huJ3parent|A\n" + parent + "\n")
print("fasta header fixed")
import subprocess
r = subprocess.run("cat " + f"{prep}/parent.fasta", shell=True, capture_output=True, text=True)
print(r.stdout)
