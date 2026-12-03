import json, os, csv
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
# verify shortlist s13 row now carries v3 metrics
for r in csv.DictReader(open(os.path.join(R1,"shortlist.csv"))):
    if "s13" in r["candidate_id"]:
        print("s13 row:", {k:r[k] for k in ("candidate_id","boltz2_hcdr3_scrmsd_A","boltz2_hcdr123_scrmsd_A","boltz2_fv_scrmsd_A")})
m=json.load(open(os.path.join(R1,"metrics.json")))
print("echo verified:", m["sequence_echo"]["verified"])
print("counts:", m["counts"])
