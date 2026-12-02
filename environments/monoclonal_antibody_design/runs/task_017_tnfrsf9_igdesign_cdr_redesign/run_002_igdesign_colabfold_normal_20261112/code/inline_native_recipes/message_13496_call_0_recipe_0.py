import json
T = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign"
fold = json.load(open(f"{T}/runs/20261112_tnfrsf9_igdesign_reconstruction/fold_set.json"))
for f in fold:
    if f["id"] != "reference_utomilumab":
        print(f["id"], f["vh"] + ":" + f["vl"])
        print()
