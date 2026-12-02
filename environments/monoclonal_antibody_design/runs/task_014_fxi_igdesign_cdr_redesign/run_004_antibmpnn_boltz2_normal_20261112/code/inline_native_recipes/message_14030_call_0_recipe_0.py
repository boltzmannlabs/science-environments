import os, json

base = "/home/boltzmann10/.sci/cache/scratch/boltz2_ref_outputs/boltz_outputs/boltz_results_1"
for root, dirs, files in os.walk(base):
    for f in files:
        p = os.path.join(root, f)
        rel = os.path.relpath(p, base)
        if not any(rel.startswith(d) for d in ("lightning_logs", "msa")):
            print(f"{rel}  ({os.path.getsize(p)} B)")