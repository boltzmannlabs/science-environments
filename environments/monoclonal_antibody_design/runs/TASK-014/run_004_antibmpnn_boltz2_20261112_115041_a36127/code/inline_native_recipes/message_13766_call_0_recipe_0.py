import json
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
jobs = json.load(open(f"{ROOT}/boltz2_scrmsd_jobs.json"))
j = [x for x in jobs if x["id"] == "task014_hcdr3_004"][0]
print(j["vh"])
print()
print(j["vl"])