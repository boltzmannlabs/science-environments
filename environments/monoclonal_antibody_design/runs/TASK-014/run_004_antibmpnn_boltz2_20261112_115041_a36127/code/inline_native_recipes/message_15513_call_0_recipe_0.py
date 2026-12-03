import json, hashlib, os

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/environments"  # placeholder fix below
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
BR = f"{ROOT}/bench_run"

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def artifact(path, source, media="application/octet-stream"):
    return {"path": os.path.relpath(path, BR).replace(os.sep, "/"),
            "sha256": sha256(path), "media_type": media, "source": source}

jobs = json.load(open(f"{BR}/complex_jobs.json"))
names = ["reference"] + [f"task014_{s}_{i:03d}" for s in ("hcdr3", "hcdr123") for i in (0, 1, 2)]

# write per-record sequence FASTAs (artifact inputs)
os.makedirs(f"{BR}/inputs", exist_ok=True)
seq_art = {}
for n in names:
    vh, vl, _ = jobs[n]
    with open(f"{BR}/inputs/{n}.fasta", "w") as f:
        f.write(f">{n}|H\n{vh}\n>{n}|L\n{vl}\n")
    seq_art[n] = f"{BR}/inputs/{n}.fasta"

# VH + FXI (antigen) artifacts
with open(f"{BR}/inputs/fxi_catalytic.fasta", "w") as f:
    f.write(">FXI_cat|chain=C|source=PDB_6HHC\n" + jobs["reference"][2] + "\n")
# reference antibody single-record seq files for request schema (one per chain)
with open(f"{BR}/inputs/reference_VH.fasta", "w") as f:
    f.write(">Osocimab_VH\n" + jobs["reference"][0] + "\n")
with open(f"{BR}/inputs/reference_VL.fasta", "w") as f:
    f.write(">Osocimab_VL\n" + jobs["reference"][1] + "\n")
print("input artifacts written:", sorted(os.listdir(f"{BR}/inputs")))