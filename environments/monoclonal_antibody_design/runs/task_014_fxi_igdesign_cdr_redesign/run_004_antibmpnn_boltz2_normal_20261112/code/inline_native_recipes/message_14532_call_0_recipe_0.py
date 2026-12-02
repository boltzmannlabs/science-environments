import json
p = "/home/boltzmann10/.sci/cache/scratch/fxi_complex_payloads/reference.fasta"
seqs = []
cur = None
for line in open(p):
    if line.startswith(">"):
        cur = ""
        seqs.append(cur)
    else:
        seqs[-1] += line.strip()
args = {"job_name": "Boltz2",
        "experiment_name": "task014_fxi_reference_complex",
        "experiment_data": {"Protein_Sequences": seqs}}
print(json.dumps(args))