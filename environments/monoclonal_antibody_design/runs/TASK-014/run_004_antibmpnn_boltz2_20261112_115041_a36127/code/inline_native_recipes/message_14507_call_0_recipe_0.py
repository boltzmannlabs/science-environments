import json
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
jobs = json.load(open(f"{ROOT}/bench_run/complex_jobs.json"))
ref = jobs["reference"]
print("VH:", ref[0][:50], "...", len(ref[0]))
print("VL:", ref[1][:50], "...", len(ref[1]))
print("FXI:", ref[2][:50], "...", len(ref[2]))
json.dump(ref, open("/home/boltzmann10/.sci/cache/scratch/fxi_ref_payload.json", "w"))