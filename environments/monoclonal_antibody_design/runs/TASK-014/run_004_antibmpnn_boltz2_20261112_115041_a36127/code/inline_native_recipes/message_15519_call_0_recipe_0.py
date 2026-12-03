import json
BR = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run"
prod = json.load(open(f"{BR}/prodigy_scores.json"))
print(json.dumps(prod, indent=1))