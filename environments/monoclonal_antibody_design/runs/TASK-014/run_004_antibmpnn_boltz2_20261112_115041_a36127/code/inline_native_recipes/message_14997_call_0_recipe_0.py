import json
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
d = json.load(open(f"{ROOT}/bench_run/local_scores.json"))
print(json.dumps(d["reference"], indent=1))
print()
print(json.dumps(d["task014_hcdr123_000"], indent=1))