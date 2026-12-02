import json
p = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results/raw/boltz2_job_map.json'
jm = {
 "invalid_excluded": [
  {"member_id": "igdesign_hcdr3_top1", "doc_id": "6b05a65bc45f4015f0eb4d4c", "experiment_name": "Boltz-2 - 20261124-145938Z - f6a9d6", "reason": "payload transcription error: hand-typed VH CDR3 (15 aa) instead of the panel ARDLGGAGQYYFVFDL (16 aa); excluded from comparison"},
  {"member_id": "igdesign_hcdr3_top1", "doc_id": "6b05a6908b9d410520f9a1e1", "experiment_name": "Boltz-2 - 20261124-150031Z - 721003", "reason": "duplicate of the same corrupted payload; excluded from comparison"}
 ],
 "jobs": {
  "native_reference": {"doc_id": "6b05a6331715676d03405c49", "experiment_name": "Boltz-2 - 20261124-145857Z - d89ba2"},
  "igdesign_hcdr3_top1": {"doc_id": "6b05a6bc1715676d03405c6e", "experiment_name": "Boltz-2 - 20261124-150114Z - b9cca3"},
  "igdesign_hcdr3_top2": {"doc_id": "6b05a6e08b9d410520f9a1fc", "experiment_name": "Boltz-2 - 20261124-150150Z - e200a7"},
  "igdesign_hcdr3_top3": {"doc_id": "6b05a70bb5e9e7e2abe1d11b", "experiment_name": "Boltz-2 - 20261124-150234Z - 8aabbf"},
  "igdesign_hcdr123_top1": {"doc_id": "6b05a723b5e9e7e2abe1d129", "experiment_name": "Boltz-2 - 20261124-150257Z - a412f6"},
  "igdesign_hcdr123_top2": {"doc_id": "6b05a73eb5e9e7e2abe1d135", "experiment_name": "Boltz-2 - 20261124-150325Z - 9281ce"},
  "igdesign_hcdr123_top3": {"doc_id": "6b05a74f6a16f64f7a9420b8", "experiment_name": "Boltz-2 - 20261124-150341Z - 541988"},
  "antibmpnn_hcdr3_top1": {"doc_id": "6b05a7601715676d03405c94", "experiment_name": "Boltz-2 - 20261124-150358Z - a9ba4c"},
  "antibmpnn_hcdr3_top2": {"doc_id": "6b05a76f8b9d410520f9a221", "experiment_name": "Boltz-2 - 20261124-150414Z - 5f8f82"},
  "antibmpnn_hcdr3_top3": {"doc_id": "6b05a77ec45f4015f0eb4d86", "experiment_name": "Boltz-2 - 20261124-150429Z - ce57c9"},
  "antibmpnn_hcdr123_top1": {"doc_id": "6b05a790c45f4015f0eb4d93", "experiment_name": "Boltz-2 - 20261124-150447Z - 647ddc"},
  "antibmpnn_hcdr123_top2": {"doc_id": "6b05a7a01715676d03405cb0", "experiment_name": "Boltz-2 - 20261124-150503Z - ee9b89"},
  "antibmpnn_hcdr123_top3": {"doc_id": "6b05a7af6a16f64f7a9420de", "experiment_name": "Boltz-2 - 20261124-150518Z - d36a3a"}
 }
}
open(p,'w').write(json.dumps(jm, indent=1))
print("job_map written; valid jobs:", len(jm['jobs']), "excluded:", len(jm['invalid_excluded']))