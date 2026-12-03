import json, hashlib, os

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
BR = f"{ROOT}/bench_run"

ev = json.load(open(f"{BR}/evidence.json"))
prod = json.load(open(f"{BR}/prodigy_scores.json"))
for n, v in prod.items():
    ev[n]["prodigy"] = {"binding_energy_kcal_mol": v["binding_energy_kcal_mol"],
                        "kd_m": v["raw"][1].split(":")[1].strip()}
json.dump(ev, open(f"{BR}/evidence.json", "w"), indent=1)

# quick sanity: all 7 records have fold+interface+prodigy+tap+sol+poly+deepsp
need = ["fold", "interface", "prodigy", "tap", "solpredict", "polyxpert", "deepsp"]
missing = {n: [k for k in need if k not in ev[n]] for n in ev if [k for k in need if k not in ev[n]]}
print("missing evidence:", missing if missing else "none — all 7 complete")