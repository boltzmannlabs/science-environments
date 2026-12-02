import json, sys, time
TOOLS = "/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/tools"
sys.path.insert(0, TOOLS)
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
out = json.load(open(f"{ROOT}/bench_run/local_scores_partial.json"))
jobs = json.load(open(f"{ROOT}/bench_run/complex_jobs.json"))
records = {"reference": jobs["reference"]}
for scope in ("hcdr3", "hcdr123"):
    for i in (0, 1, 2):
        n = f"task014_{scope}_{i:03d}"
        records[n] = jobs[n]

t0 = time.time()
from abmelt_scorer import AbMeltScorer
ab = AbMeltScorer()
for name, (vh, vl, _) in records.items():
    r = ab.score(vh, vl)
    out[name].update({f"abmelt_{k}": v for k, v in r.items()})
print(f"AbMelt done {time.time()-t0:.1f}s")
for name in records:
    print(name, {k: v for k, v in out[name].items() if k.startswith("abmelt")})