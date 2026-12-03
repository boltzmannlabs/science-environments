import json
# task_002 agcdr run: how the outputs were consumed + where agcdr raw landed
r = json.load(open("/home/boltzmann10/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/run_004_agcdr_antibmpnn/run.json"))
import re
txt = json.dumps(r)
# find outcome
print(json.dumps(r.get("outcome", {}), indent=1)[:800])
