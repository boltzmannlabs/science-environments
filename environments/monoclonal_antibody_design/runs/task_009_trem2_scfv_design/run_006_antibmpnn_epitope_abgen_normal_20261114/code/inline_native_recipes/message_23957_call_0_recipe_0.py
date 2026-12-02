import json
c = json.load(open("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched/inputs/execution_records/full_config.json"))
tr = c.get("task_requirements", {})
print(json.dumps(tr, indent=1))
