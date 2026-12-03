import hashlib, yaml
BASE = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T = "task_001_her2_trastuzumab_interaction_optimization"
ryp = BASE + "/src/%s/run_001_antibmpnn_matched/run.yaml" % T
cfgp = BASE + "/configs/%s/run_001_antibmpnn_matched.json" % T
h = hashlib.sha256(open(cfgp, "rb").read()).hexdigest()
doc = yaml.safe_load(open(ryp))
doc["config"]["sha256"] = h
doc["counts"] = {
    "designed_workflows": 3, "selected_workflows": 1, "executed_workflows": 1,
    "generated_sequences": 40, "unique_candidates": 38, "evaluated_candidates": 8,
    "jobs_ledger": "inputs/job_map.json (25 entries)",
}
doc["stages"] = [
    {"stage": "S0_prep", "status": "complete"},
    {"stage": "S1_design", "status": "complete", "tool": "AntiBMPNN", "doc_id": "6af8461a9850a93adf67cb88"},
    {"stage": "S2_verify", "status": "complete"},
    {"stage": "S3_structure", "status": "complete", "tool": "Boltz2", "n_jobs": 9},
    {"stage": "S4_affinity", "status": "complete", "tool": "Prodigy", "n_jobs": 9},
    {"stage": "S5_evaluation", "status": "complete"},
]
doc["last_update"] = "2026-11-14 14:12:00+00:00"
yaml.safe_dump(doc, open(ryp, "w"), sort_keys=False)
print("run.yaml updated; config sha256:", h[:16], "...")
