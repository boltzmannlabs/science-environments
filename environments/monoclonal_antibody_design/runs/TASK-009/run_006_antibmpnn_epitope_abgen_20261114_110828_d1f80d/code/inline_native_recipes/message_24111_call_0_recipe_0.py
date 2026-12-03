import json
from pathlib import Path
for lane, p in [("corr", Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample001/antibmpnn_artifacts/fixed_pdbs.jsonl")),
                ("agcdr", Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_agcdr_backbone/raw/antibmpnn_local_run5/antibmpnn_artifacts/fixed_pdbs.jsonl"))]:
    for ln in open(p):
        d = json.loads(ln)
        pdb = d.get("pdb_name") or d.get("name")
        # print L chain fixed/design info
        keys = {k: (len(v) if hasattr(v,'__len__') else v) for k,v in d.items() if k != "pdb_name"}
        print(lane, pdb, str(keys)[:400])
        break
