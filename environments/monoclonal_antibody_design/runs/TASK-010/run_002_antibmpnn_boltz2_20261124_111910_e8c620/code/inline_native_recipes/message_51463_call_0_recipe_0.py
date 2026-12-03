import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev={"artifacts":[
 {"path":R+"/runs_w1_v2/predictions/manifest.json","role":"pred_pt_dir","sha256":sha(R+"/runs_w1_v2/predictions/manifest.json")},
 {"path":R+"/runs_w1_v2/convert_report.json","role":"report","sha256":sha(R+"/runs_w1_v2/convert_report.json")}],
 "checks":{"converted":75,"failed":0,"length_changed":["7kmh_A_B_C"],"fw_rmsd_median":0.0,"fw_rmsd_max":0.453,
 "contract":"P4-validated .pt (complex_id, cdr_type=H3, pred_coords/true_coords, pred_sequence/true_sequence)"},
 "outcome":"success",
 "summary":"All 75 DiffAb designs converted to prediction .pt under the P4-validated contract; framework-Kabsch placement into native frame (median 0.0A, max 0.45A); one length-changing design (7kmh_A_B_C) flagged for sequence-metrics-only"}
json.dump(ev,open(R+'/runs_w1_v2/w1s2_evidence.json','w'),indent=2); print('ok')
