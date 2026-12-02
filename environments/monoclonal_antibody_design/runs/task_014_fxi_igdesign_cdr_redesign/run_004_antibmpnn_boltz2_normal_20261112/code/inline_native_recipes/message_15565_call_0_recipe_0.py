# measurement.reason + full measurement properties
import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
ds = json.load(open(f"{S}/shared/definitions.schema.json"))
m = ds["$defs"]["measurement"]
print("reason:", json.dumps(m["properties"]["reason"], indent=None)[:300])
print("all props:", list(m["properties"].keys()))
# check local_scores keys to map TAP/sol/poly values
import json as j
BR = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run"
ls = j.load(open(f"{BR}/local_scores.json"))
print("\nsample keys:", sorted(ls["reference"].keys()))