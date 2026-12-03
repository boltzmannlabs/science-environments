import json
BR = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run"
ev = json.load(open(f"{BR}/evidence.json"))
ls = json.load(open(f"{BR}/local_scores.json"))
# fix empty sol/poly dict mapping with correct prefixes
for n in ev:
    ev[n]["solpredict"] = {k: v for k, v in ls[n].items() if k.startswith("solp_")}
    ev[n]["polyxpert"] = {k: v for k, v in ls[n].items() if k.startswith("polyx_")}
    ev[n]["tap_full"] = {k: v for k, v in ls[n].items() if k in ("developability", "psh", "ppc", "pnc", "sfvcsp", "cdr_total_length", "cdr_hydrophobicity", "tap_flags")}
json.dump(ev, open(f"{BR}/evidence.json", "w"), indent=1)
# Framework identity: mutations all inside CDR spans? (CDR1 31-35, CDR2 50-56, CDR3 98-110, 1-based H)
jobs = json.load(open(f"{BR}/complex_jobs.json"))
cdrs = [(31, 35), (50, 56), (98, 110)]
for n in ev:
    if n == "reference":
        continue
    muts = ev[n]["identity"]["mutations_vs_reference"]
    outside = [m for m in muts if not any(a <= int(m[1:-1]) <= b for a, b in cdrs)]
    print(n, "mutations:", len(muts), "outside-CDR:", outside if outside else "none")