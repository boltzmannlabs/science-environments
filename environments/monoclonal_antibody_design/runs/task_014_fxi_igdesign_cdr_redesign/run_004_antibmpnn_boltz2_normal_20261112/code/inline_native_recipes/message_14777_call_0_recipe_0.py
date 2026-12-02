import json
D = "/home/boltzmann10/.sci/cache/scratch/fxi_complex_payloads"
for name in ("task014_hcdr3_001", "task014_hcdr3_002"):
    seqs = []
    for line in open(f"{D}/{name}.fasta"):
        if line.startswith(">"):
            seqs.append("")
        else:
            seqs[-1] += line.strip()
    # print just the VH (chain that differs) + short id of others
    print(name)
    print("VH:", seqs[0])
    print("VL==ref:", seqs[1][:20], "...", len(seqs[1]))
    print("FXI==ref:", seqs[2][:20], "...", len(seqs[2]))
    print()