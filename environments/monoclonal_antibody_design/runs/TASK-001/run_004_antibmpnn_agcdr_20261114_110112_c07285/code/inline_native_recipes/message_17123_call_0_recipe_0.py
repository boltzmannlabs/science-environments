import json
INP = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs"
p = json.load(open(INP + "/boltz2_payloads.json"))
# print candidate payloads 2..9 (skip reference, already run) as compact JSON lines for submission
for x in p[1:]:
    print(x["candidate_id"])
    print(json.dumps(x["experiment_data"]))
