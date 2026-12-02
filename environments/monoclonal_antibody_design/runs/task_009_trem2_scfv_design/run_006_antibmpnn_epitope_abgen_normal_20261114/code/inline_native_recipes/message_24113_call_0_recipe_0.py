import json
from pathlib import Path
p = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample001/antibmpnn_artifacts/fixed_pdbs.jsonl")
for ln in open(p):
    d = json.loads(ln)
    name = list(d.keys())[0]
    body = d[name]
    print("top key:", name, "| inner keys:", list(body.keys()) if isinstance(body, dict) else type(body))
    if isinstance(body, dict):
        for ch, v in body.items():
            print(" ", ch, ":", json.dumps(v)[:300])
    break
