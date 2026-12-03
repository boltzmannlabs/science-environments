import json
RUN = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
r = json.load(open(RUN + "/inputs/execution_records/full_config.json"))
st = r["workflow_plan"]["stages"]
for s in st:
    print("== stage:", json.dumps(s)[:600], "\n")
