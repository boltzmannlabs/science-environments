import json, os

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
BR = f"{ROOT}/bench_run"
local = json.load(open(f"{BR}/local_scores.json"))
jobs = json.load(open(f"{BR}/complex_jobs.json"))
names = ["reference"] + [f"task014_{s}_{i:03d}" for s in ("hcdr3", "hcdr123") for i in (0, 1, 2)]

evidence = {}
for n in names:
    e = {}
    e["identity"] = {"vh_length": len(jobs[n][0]), "vl_length": len(jobs[n][1]),
                     "mutations_vs_reference": [f"{jobs['reference'][0][p]}{p+1}{jobs[n][0][p]}" for p in range(len(jobs['reference'][0])) if jobs['reference'][0][p] != jobs[n][0][p]]}
    ls = local.get(n, {})
    e["tap"] = {k: v for k, v in ls.items() if k.startswith("tap_")}
    e["solpredict"] = {k: v for k, v in ls.items() if k.startswith("sol_")}
    e["polyxpert"] = {k: v for k, v in ls.items() if k.startswith("poly_")}
    e["deepsp"] = {k: v for k, v in ls.items() if k.startswith("deepsp_")}
    e["abmelt"] = {k: v for k, v in ls.items() if k.startswith("abmelt_")}
    for tag, res in (("fold", 1), ("interface", 2)):
        cf = f"{BR}/complexes/{n}/boltz_outputs/boltz_results_{res}/predictions/{res}/confidence_{res}_model_0.json"
        if os.path.exists(cf):
            c = json.load(open(cf))
            e[tag] = {"ptm": round(c["ptm"], 4), "iptm": round(c["iptm"], 4), "complex_plddt": round(c["complex_plddt"], 4)}
    evidence[n] = e

json.dump(evidence, open(f"{BR}/evidence.json", "w"), indent=1)
print("records:", len(evidence))
print("prodigy json exists:", os.path.exists(f"{BR}/prodigy_scores.json"))
print("reference fold/interface:", evidence["reference"].get("fold"), evidence["reference"].get("interface"))