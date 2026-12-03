import json
jobs = json.load(open("/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/boltz2_scrmsd_jobs.json"))
for j in jobs[1:]:
    print(j["id"])
    print(j["vh"])
    print()