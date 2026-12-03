import json
T = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign"
jobs = {
 "reference_utomilumab": "6af6ba963faf01920dce5d0f",
 "hcdr3_only_rank1": "6af6baba151859e2f5a9eec9",
 "hcdr3_only_rank2": "6af6bacbd9fa23e54d2e4061",
 "hcdr3_only_rank3": "6af6bae69a6c9ab9e9fe48e1",
 "hcdr3_only_rank4": "6af6bb0b9a6c9ab9e9fe4928",
 "hcdr3_only_rank5": "6af6bb1c9a6c9ab9e9fe4936",
 "hcdr123_rank21": "6af6bb4f87cb4c31f6363620",
 "hcdr123_rank22": "6af6bb5d9a6c9ab9e9fe4948",
 "hcdr123_rank23": "6af6bb713faf01920dce5d4f",
 "hcdr123_rank24": "6af6bb7f151859e2f5a9ef02",
 "hcdr123_rank25": "6af6bb8e151859e2f5a9ef0d",
}
json.dump(jobs, open(f"{T}/runs/20261112_tnfrsf9_igdesign_reconstruction/af2_jobs.json","w"), indent=1)
print("saved", len(jobs), "job IDs")
