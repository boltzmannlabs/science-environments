import json
DEST = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run/complexes/reference"
for i in (1, 2):
    m = json.load(open(f"{DEST}/boltz_outputs/boltz_results_{i}/processed/manifest.json"))
    r = json.load(open(f"{DEST}/boltz_outputs/boltz_results_{i}/processed/records/{i}.json"))
    print(f"=== results_{i} manifest ===")
    print(json.dumps(m, indent=1)[:500])
    print(f"--- record {i} ---")
    print(json.dumps(r, indent=1)[:500])
    print()