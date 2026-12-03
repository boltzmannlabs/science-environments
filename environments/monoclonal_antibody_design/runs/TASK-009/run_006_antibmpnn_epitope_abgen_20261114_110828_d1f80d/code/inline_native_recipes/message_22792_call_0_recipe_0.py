# task_002 run_004 AntiBMPNN input chain inventory (the lane that completed)
import os, glob
# find the task_002 run_004 submitted request
reqs = glob.glob("/home/boltzmann10/science-environments/environments/antibody_design/src/task_002*/run_004*/inputs/submitted_requests/*.json")
import json
for r in sorted(reqs):
    d = json.load(open(r))
    ed = d.get("experiment_data", {})
    if ed.get("input_path") and "antibmpnn" in json.dumps(d).lower():
        print(os.path.basename(r), "->", ed.get("input_path"), "mask:", ed.get("residue_positions_to_design"))
