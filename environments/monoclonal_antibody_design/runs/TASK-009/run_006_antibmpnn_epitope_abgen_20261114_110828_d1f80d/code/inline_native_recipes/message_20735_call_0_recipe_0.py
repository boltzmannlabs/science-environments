import json
d = json.load(open("/home/boltzmann10/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_003_antibmpnn_native_backbone/run.json"))
print(json.dumps(d, indent=1)[:2500])
