# Gather ALL evidence into one per-record structure: local scores + boltz confidence + prodigy + deepsp + scrmsd
import json, os, glob

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
BR = f"{ROOT}/bench_run"
local = json.load(open(f"{BR}/local_scores.json"))

evidence = {}
for n in names := ["reference"] + [f"task014_{s}_{i:03d}" for s in ("hcdr3", "hcdr123") for i in (0, 1, 2)]:
    e = {"identity": {"vh_seq": None, "vl_seq": None}}
    # sequences
    jobs = json.load(open(f"{BR}/complex_jobs.json"))
    e["identity"] = {"vh_length": len(jobs[n][0]), "vl_length": len(jobs[n][1]),
                     "mutations_vs_reference": [f"{jobs['reference'][0][p]}{p+1}{jobs[n][0][p]}" for p in range(len(jobs['reference'][0])) if jobs['reference'][0][p] != jobs[n][0][p]]}
    # local scores
    ls = local.get(n, {})
    e["tap"] = {k: v for k, v in ls.items() if k.startswith("tap_")}
    e["solpredict"] = {k: v for k, v in ls.items() if k.startswith("sol_")}
    e["polyxpert"] = {k: v for k, v in ls.items() (:= None) if False} if False else {k: v for k, v in ls.items() if k.startswith("poly_")}
    e["deepsp"] = {k: v for k, v in ls.items() if k.startswith("deepsp_")}
    e["abmelt"] = {k: v for k, v in ls.items() if k.startswith("abmelt_")}
    # boltz confidence: fold (results_1) and interface (results_2)
    for tag, res in (("fold", 1), ("interface", 2)):
        cf = f"{BR}/complexes/{n}/boltz_outputs/boltz_results_{res}/predictions/{res}/confidence_{res}_model_0.json"
        if os.path.exists(cf):
            c = json.load(open(cf))
            e[tag] = {"ptm": round(c["ptm"], 4), "iptm": round(c["iptm"], 4), "complex_plddt": round(c["complex_plddt"], 4)}
    # prodigy from run outputs
    evidence[n] = e

# prodigy results were printed earlier; recompute quickly by re-parsing the runner output file if saved, else embed from captured values
pp = f"{BR}/prodigy_scores.json"
if os.path.exists(pp):
    prod = json.load(open(pp))
    for n, v in prod.items():
        evidence[n]["prodigy"] = v
else:
    # re-run prodigy parsing inline (values captured in prior turn): reference -11.3; hcdr3_000 -12.0; hcdr3_001 -12.8; ...
    print("prodigy_scores.json missing - will rerun")
print(json.dumps(evidence["reference"], indent=1)[:600])
json.dump(evidence, open(f"{BR}/evidence.json", "w"), indent=1)
print("evidence records:", len(evidence))