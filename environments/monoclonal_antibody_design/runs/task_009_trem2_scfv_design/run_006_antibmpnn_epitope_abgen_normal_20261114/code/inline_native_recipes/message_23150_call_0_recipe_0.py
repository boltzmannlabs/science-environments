import json, glob
m = json.load(open('/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/metrics.json'))
rows = m.get('samples') or m.get('candidates') or m
print(json.dumps(rows, indent=1)[:1500])
