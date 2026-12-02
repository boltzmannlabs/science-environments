import json
D = "/home/boltzmann10/.sci/cache/scratch/fxi_complex_payloads"
seqs = []
cur = None
for line in open(f"{D}/task014_hcdr3_000.fasta"):
    if line.startswith(">"):
        cur = ""
        seqs.append(cur)
    else:
        seqs[-1] += line.strip()
args = {"job_name": "Boltz2", "experiment_name": "task014_hcdr3_000_complex3",
        "experiment_data": {"Protein_Sequences": seqs}}
print(json.dumps(args))