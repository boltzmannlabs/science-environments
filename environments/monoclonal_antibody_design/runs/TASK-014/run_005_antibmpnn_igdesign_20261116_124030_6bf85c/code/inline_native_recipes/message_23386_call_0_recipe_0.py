# final render: pixel check + confirm derived strings in figure source; refresh inventories
from PIL import Image
import numpy as np, os, csv, hashlib, json
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
FIG=f"{N}/benchmark/monoclonal_antibody_design/{T}/figures"
for f in sorted(os.listdir(FIG)):
    a=np.array(Image.open(os.path.join(FIG,f)).convert("L"))
    dark=(a[:12,:]<200).sum()+(a[-12:,:]<200).sum()+(a[:,:12]<200).sum()+(a[:,-12:]<200).sum()
    print(f"{f}: {a.shape[1]}x{a.shape[0]} border dark px = {dark}")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
R1s=os.path.join(N,"src",T,"run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R1s,"inputs","execution_records")
changed=[(f"src/{T}/make_figures.py","figure generator (weighted-mean labels, data-derived)"),
         (f"benchmark/monoclonal_antibody_design/{T}/figures/results_comparison.png","public benchmark figure"),
         (f"benchmark/monoclonal_antibody_design/{T}/figures/workflow_results.png","public benchmark figure (data-derived)")]
for name in ("run_files.csv","saved_artifacts.csv"):
    p=os.path.join(ER,name) if name=="run_files.csv" else os.path.join(R1s,"inputs",name)
    rows=list(csv.reader(open(p))); idx={r[0]:i for i,r in enumerate(rows)}
    for rel,role in changed:
        fp=os.path.join(N,rel)
        e=[rel,h(fp),str(os.path.getsize(fp))]+([role] if name=="saved_artifacts.csv" else [])
        rows[idx[rel]]=e if rel in idx else rows+[e]
    with open(p,"w",newline="") as f: csv.writer(f).writerows(rows)
print("inventories refreshed:", len(rows)-1, "entries (last)")
rp=os.path.join(N,"results",T,"run_001_antibmpnn_fixed_backbone","run.json")
d=json.load(open(rp))
cfg=os.path.join(N,"configs",T,"run_001_antibmpnn_fixed_backbone.json")
yaml=f"""task_id: {T}
run_id: run_001_antibmpnn_fixed_backbone
config:
  path: ../../../results/{T}/run_001_antibmpnn_fixed_backbone/run.json
  sha256: {h(rp)}
config_sha256_16: {h(rp)[:16]}
status: completed
workflow_id: antibmpnn_fixed_backbone_cdr_redesign
consolidated_utc: '2026-11-16T19:05:00+00:00'
config_json: ../../../configs/{T}/run_001_antibmpnn_fixed_backbone.json
config_sha256: {h(cfg)}
"""
open(os.path.join(R1s,"run.yaml"),"w").write(yaml)
print("run.yaml hashes refreshed")
