import json
p = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run/benchmark_submission/metrics.json"
m = json.load(open(p))
m["provenance"]["agent_run"]["execution_backend"] = "other"
json.dump(m, open(p, "w"), indent=1)
print("fixed execution_backend")