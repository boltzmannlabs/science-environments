import json, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
metrics={
 "schema":"metrics_v1",
 "task_id":"task_011_il17a_igdesign_cdr_redesign",
 "metric_definitions":{
  "AAR":"per-CDR amino-acid recovery = identical positions / evaluated positions on masked native reconstruction; higher better",
  "scRMSD":"backbone N,CA,C,O RMSD (Angstrom) vs experimental 6PPG Fv after single Kabsch fit on framework (excludes HCDR1/2/3 and VL CDRs); lower better",
  "pLDDT":"mean per-residue B-factor from Boltz2 (0-100)"
 },
 "structural_scope":{"reference":"6PPG chains H(1-123) L(1-108)","fit":"framework only","regions":["hcdr1","hcdr2","hcdr3","hcdr123","fv"]},
 "native_recovery":{
  "hcdr3_scope":{"one_shot":0.5,"best_of_100":0.6875,"pool_mean":0.518125,"samples":101,"native":"ARDIGGFGEFYWNFGL","positions":16},
  "hcdr123_scope":{"one_shot":{"hcdr1":0.75,"hcdr2":0.75,"hcdr3":0.4375},
                   "best_of_100":{"hcdr1":0.875,"hcdr2":1.0,"hcdr3":0.6875},
                   "pool_mean":{"hcdr1":0.78,"hcdr2":0.84,"hcdr3":0.5175},"samples":101}
 },
 "structural_consistency":{
  "native_control":{"fv":0.6316,"hcdr3":0.4902,"vh_plddt":97.74},
  "best_candidate":{"id":"igdesign_hcdr3_top1","fv":0.8161,"hcdr3":1.5868},
  "candidate_range":{"fv_min":0.8161,"fv_max":1.4761}
 },
 "candidate_count":12,"sampling":{"igdesign":"1-shot + 100 per scope","antibmpnn":"40 per scope"},
 "provenance":{
  "reference_csv_sha256":"71aeb8448410ddadd9ca65c126b7663399a5357eb51ffc80918c01071d24dd44",
  "structure_6ppg_sha256":"7f7a19d44452c1e5014586cd208b7c587af152af8fe7abbbfd161f79a512a93f",
  "complex_hlf_sha256":"cf30af10e02f3df8e7edbfb2989c3ae316464f1897fb9b92c5f75094a72a9eb1",
  "igdesign_revision":"70431eef","antibmpnn_model":"antibmpnn_020","boltz2_remote":"Boltz-2 platform jobs (13 valid, 4 excluded transcription/service failures)"
 },
 "caveats":["computational recovery/scRMSD do not establish experimental affinity or function",
            "6PPG antigen is IL-17FF (dual-specific antibody); no IL-17A complex deposited",
            "released CSV scRMSD rows use different predictors/protocols (ABB2/ABB3/ABB3-LM/ESMFold) - reference context only"]
}
json.dump(metrics, open(os.path.join(TASK,'results','metrics.json'),'w'), indent=1)
print("metrics.json written")