import json, os, hashlib, datetime

ENV = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
TASK = "task_001_her2_trastuzumab_interaction_optimization"
RUN = "run_001_antibmpnn_matched"
RUNS = ["run_001_antibmpnn_matched", "run_002_agcdr_backbone", "run_003_igdesign_inverse_fold"]
NOW = "2026-11-14T11:09:09Z"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1<<16), b""):
            h.update(c)
    return h.hexdigest()

inp = os.path.join(ENV, "src", TASK, RUN, "inputs")
hashes = {f: sha(os.path.join(inp, f)) for f in sorted(os.listdir(inp)) if os.path.isfile(os.path.join(inp, f))}
print(json.dumps(hashes, indent=1))
