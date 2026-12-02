import json
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
jobs = json.load(open(f"{ROOT}/boltz2_scrmsd_jobs.json"))
registry = {
    "reference": "6af6b5d48899a3fb40e077b2",
    "task014_hcdr3_000": "6af6b60f9a6c9ab9e9fe4754",
    "task014_hcdr3_001": "6af6b623d9fa23e54d2e3f07",
    "task014_hcdr3_002": "6af6b6378899a3fb40e077c3",
    "task014_hcdr3_003": "6af6b64c9a6c9ab9e9fe4762",
    "task014_hcdr3_004": "6af6b660d9fa23e54d2e3f16",
    "task014_hcdr123_000": "6af6b6739a6c9ab9e9fe476f",
    "task014_hcdr123_001": "6af6b68787cb4c31f6363514",
    "task014_hcdr123_002": "6af6b69d8899a3fb40e077d2",
    "task014_hcdr123_003": "6af6b6ad87cb4c31f6363520",
    "task014_hcdr123_004": "6af6b6bfd9fa23e54d2e3f26",
}
assert len(registry) == 11 == len(jobs), (len(registry), len(jobs))
with open(f"{ROOT}/boltz2_doc_ids.json", "w") as f:
    json.dump(registry, f, indent=2)
print("11 doc IDs saved:", sum(1 for _ in registry))