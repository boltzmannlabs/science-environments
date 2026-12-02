import json
BR = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run"
ls = json.load(open(f"{BR}/local_scores.json"))
ev = json.load(open(f"{BR}/evidence.json"))
# print one candidate's full local + evidence for mapping
n = "task014_hcdr3_001"
print(json.dumps(ls[n], indent=1))
print("\nevidence:", json.dumps(ev[n], indent=1)[:800])
print("\nbiophi reference:", ls["reference"].get("biophi_humanness"), ls["reference"].get("biophi_immunogenicity_risk"))