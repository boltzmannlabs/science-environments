import json, hashlib
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
jobs = json.load(open(f"{ROOT}/bench_run/complex_jobs.json"))
D = "/home/boltzmann10/.sci/cache/scratch/fxi_complex_payloads"
import os; os.makedirs(D, exist_ok=True)
for name, seqs in jobs.items():
    for i, s in enumerate(seqs):
        assert set(s) <= set("ACDEFGHIKLMNPQRSTVWY"), f"{name} seq{i} has non-standard chars!"
    h = hashlib.sha256("|".join(seqs).encode()).hexdigest()[:12]
    with open(f"{D}/{name}.fasta", "w") as f:
        for label, s in zip(("VH", "VL", "FXI"), seqs):
            f.write(f">{name}|{label}|len={len(s)}\n")
            for j in range(0, len(s), 80):
                f.write(s[j:j+80] + "\n")
    print(f"{name}: VH={len(seqs[0])} VL={len(seqs[1])} FXI={len(seqs[2])} sha={h}")