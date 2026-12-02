import json
D = "/home/boltzmann10/.sci/cache/scratch/fxi_complex_payloads"
for name in ("task014_hcdr123_001", "task014_hcdr123_002"):
    seqs = []
    for line in open(f"{D}/{name}.fasta"):
        if line.startswith(">"):
            seqs.append("")
        else:
            seqs[-1] += line.strip()
    print(name, "VH:")
    print(seqs[0])
    print()