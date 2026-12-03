import json
p = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/run.json"
d = json.load(open(p))
print(json.dumps(d, indent=1)[:1800])
