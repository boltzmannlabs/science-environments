import json
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
r = json.load(open(f"{ROOT}/bench_run/complex_resubmit_docids.json"))
for k, v in r.items():
    print(k, v["docId"])