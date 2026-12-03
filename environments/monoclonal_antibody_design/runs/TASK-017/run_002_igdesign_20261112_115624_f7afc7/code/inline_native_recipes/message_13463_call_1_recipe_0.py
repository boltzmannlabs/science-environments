import pandas as pd, json
T = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign"
sl = pd.read_csv(f"{T}/results/tnfrsf9_results/shortlist.csv")
print(sl[["scope","rank","HCDR3","mutations_vs_reference","independent_loss"]].head(12).to_string())
# folding set: reference + top5 per scope
fold = []
ref = sl[sl.scope=="reference"].iloc[0]
fold.append({"id":"reference_utomilumab","vh":ref.VH,"vl":ref.VL,"scope":"reference","rank":0})
for sc in ["hcdr3_only","hcdr123"]:
    sub = sl[sl.scope==sc].head(5)
    for _,r in sub.iterrows():
        fold.append({"id":f"{sc}_rank{int(r['rank'])}","vh":r.VH,"vl":r.VL,"scope":sc,"rank":int(r["rank"])})
json.dump(fold, open(f"{T}/runs/20261112_tnfrsf9_igdesign_reconstruction/fold_set.json","w"), indent=1)
print("\nFOLD SET:", len(fold))
for f in fold: print(f["id"], len(f["vh"]), len(f["vl"]))
