import json
p = json.load(open("/home/boltzmann10/.sci/cache/scratch/task009_igdesign_payloads.json"))
for t in p:
    if "cand001" in t["experiment_data"]["experiment_name"]:
        print(t["experiment_data"]["experiment_name"])
        print("TREM2:", t["experiment_data"]["Protein_Sequences"][0])
        print("SCFV:", t["experiment_data"]["Protein_Sequences"][1])
        print("len scfv:", len(t["experiment_data"]["Protein_Sequences"][1]))