import json, os
inp = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs"
m = {"jobs": [{"stage": "S1_design", "tool": "AntiBMPNN", "experiment_name": "AntiBMPNN - 20261114-112037Z - eaa1a3", "doc_id": "6af844059de6b44b075d79e0", "input_s3": "users/68d12a5de5b6a2fdc0e3c443/1794655224765/complex_fv_her2.pdb", "input_sha256": "4e774d2a59edbe1e9dbfcf88e15a0a483b7021d46b1a31f5cf171e09cbfc5ac9", "payload": {"chains_to_design": ["H","L"], "generation_count": 40, "residue_positions_to_design": {"H": "31-35,50-65,95-102", "L": "24-34,50-56,89-97"}}, "submitted": "2026-11-14T11:20:37Z"}]}
with open(os.path.join(inp, "job_map.json"), "w") as f:
    json.dump(m, f, indent=2)
print("job map written", os.path.join(inp, "job_map.json"))
