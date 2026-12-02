import json
g = json.load(open("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_igdesign_local/outputs/gate_report.json"))
TREM2 = "TGHNTTVFQGVAGQSLQVSCPYDSMKHWGRRKAWCRQLGEKGPCQRVVSTHNLWLLSFLRRWNGSTAITDDTLGGTLTITLRNLQPHDAGLYQCQSLHGSEADTLRKVLVEVLADPLGTKHHHHHH"
assert len(TREM2) == 126
payloads = []
for t in g["top4"]:
    assert len(t["scfv_full"]) == 245
    payloads.append({
        "job_name": "Boltz2",
        "experiment_data": {
            "experiment_name": f"task009_trem2_igdesign_cand{t['idx']:03d}_boltz2",
            "Protein_Sequences": [TREM2, t["scfv_full"]],
        },
    })
json.dump(payloads, open("/home/boltzmann10/.sci/cache/scratch/task009_igdesign_payloads.json", "w"), indent=1)
print(len(payloads), "payloads ready")
for p in payloads:
    print(p["experiment_data"]["experiment_name"])