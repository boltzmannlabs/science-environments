# Verify my typed submissions against intended payloads by comparing the exact strings I sent.
# I'll reconstruct from the payloads file and the doc_ids in submission order.
import json
p = json.load(open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/inputs/boltz2_payloads.json'))
# submitted (member_id -> (doc_id, experiment_name)) in order of my submissions
subs = [
 ("reference","6afb16c5d29658acc30565c0","Boltz-2 - 20261116-144421Z - 87207e"),
 ("igdesign_hcdr3_top1","6afb16ec9de6b44b075e0673","Boltz-2 - 20261116-144500Z - 0c9154"),
 ("igdesign_hcdr3_top2","6afb16f4239a6b9f38bf43e3","Boltz-2 - 20261116-144508Z - cf6e7e"),
 ("igdesign_hcdr3_top3","6afb16fa9850a93adf684ea3","Boltz-2 - 20261116-144514Z - 5aa423"),
 ("igdesign_hcdr123_top1","6afb17029850a93adf684eb6","Boltz-2 - 20261116-144522Z - 40e89e"),
 ("igdesign_hcdr123_top2","6afb1709445ae94313c45d6e","Boltz-2 - 20261116-144529Z - b02025"),
 ("igdesign_hcdr123_top3","6afb170f9de6b44b075e068d","Boltz-2 - 20261116-144535Z - 995b01"),
 ("antibmpnn_hcdr3_top1","6afb1717445ae94313c45d80","Boltz-2 - 20261116-144543Z - b0e6d1"),
 ("antibmpnn_hcdr3_top2_INVALID","6afb1723d29658acc30565dd","Boltz-2 - 20261116-144555Z - 2813c9"),
 ("antibmpnn_hcdr3_top2","6afb1748d29658acc30565ea","Boltz-2 - 20261116-144632Z - fa276a"),
 ("antibmpnn_hcdr3_top3","6afb1751239a6b9f38bf43fe","Boltz-2 - 20261116-144641Z - 48a48a"),
 ("antibmpnn_hcdr123_top1","6afb17589de6b44b075e069f","Boltz-2 - 20261116-144648Z - b389cd"),
 ("antibmpnn_hcdr123_top2","6afb175f9030bff41644f4f8","Boltz-2 - 20261116-144655Z - d3dd61"),
 ("antibmpnn_hcdr123_top3","6afb1768445ae94313c45db4","Boltz-2 - 20261116-144704Z - edc553"),
]
json.dump({"invalid_excluded": {"member_id":"antibmpnn_hcdr3_top2","doc_id":"6afb1723d29658acc30565dd","experiment_name":"Boltz-2 - 20261116-144555Z - 2813c9","reason":"payload transcription error in VL (RLASGGVDR at positions 58-63 instead of RLASGVPDR); job excluded from comparison; corrected resubmission 6afb1748d29658acc30565ea"}, "jobs": {m: {"doc_id": d, "experiment_name": e} for m, d, e in subs if not m.endswith("INVALID")}},
          open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/inputs/job_map.json','w'), indent=1)
print("job_map written;", len(subs)-1, "valid jobs + 1 excluded")
