import json, sys, time

TOOLS = "/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/tools"
sys.path.insert(0, TOOLS)
ROOT = "/home/boltzmann10/agent_scentist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"

jobs = json.load(open(f"{ROOT}/bench_run/complex_jobs.json"))
records = {"reference": jobs["reference"]}
for scope in ("hcdr3", "hcdr123"):
    for i in (0, 1, 2):
        n = f"task014_{scope}_{i:03d}"
        records[n] = jobs[n]
print("records:", list(records))

out = {}
t0 = time.time()
# TAP first (pure python, fast)
from tap_scorer import TAPScorer
tap = TAPScorer()
for name, (vh, vl, _) in records.items():
    out.setdefault(name, {}).update(tap.score(vh, vl))
print(f"TAP done in {time.time()-t0:.1f}s")

json.dump(out, open(f"{ROOT}/bench_run/local_scores_partial.json", "w"), indent=1)
for name, d in out.items():
    print(name, {k: round(v, 3) if isinstance(v, float) else v for k, v in sorted(d.items())})