from PIL import Image
import numpy as np, os, json
FIG="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign/figures"
for f in sorted(os.listdir(FIG)):
    a=np.array(Image.open(os.path.join(FIG,f)).convert("L"))
    band=12
    dark=(a[:band,:]<200).sum()+(a[-band:,:]<200).sum()+(a[:,:band]<200).sum()+(a[:,-band:]<200).sum()
    print(f"{f}: {a.shape[1]}x{a.shape[0]} 12px-border dark px = {dark}")
# echo the derived values now baked into the workflow PNG
src=open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/make_figures.py").read()
for bad in ("0.715","df02d18c","227/227","v3 corrected","↑"):
    print(f"source contains {bad!r}:", bad in src)
import csv
R1="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone"
rows=list(csv.DictReader(open(f"{R1}/candidates.csv")))
h3=[float(r["designed_scope_aar"]) for r in rows if r["candidate_id"].startswith("t014r001_hcdr3")]
h123=[float(r["designed_scope_aar"]) for r in rows if r["candidate_id"].startswith("t014r001_hcdr123")]
print(f"derived run_001: best {max(h3):.4f}/{max(h123):.4f} mean {sum(h3)/len(h3):.4f}/{sum(h123)/len(h123):.4f}")
m2=json.load(open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/metrics.json"))
print("derived run_002 1-shot:", m2["aar"]["hcdr3_1shot"]["one_shot"]["overall_aar"], m2["aar"]["hcdr123_1shot"]["one_shot"]["overall_aar"])
