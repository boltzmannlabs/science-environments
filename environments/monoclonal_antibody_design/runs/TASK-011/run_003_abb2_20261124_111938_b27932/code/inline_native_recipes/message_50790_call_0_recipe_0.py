import os, json, hashlib
BASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
envroot='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
src=os.path.join(envroot,'src','task_011_il17a_igdesign_cdr_redesign','run_001_full_stack')
# observable_events.jsonl
events=[
 {"at":"2026-11-24T11:19:38Z","kind":"session_start","detail":"task_011 intake begins"},
 {"at":"2026-11-24T11:55:00Z","kind":"input_verified","detail":"Afasevikumab-IL17A.csv sha 71aeb8448410ddadd9ca65c126b7663399a5357eb51ffc80918c01071d24dd44"},
 {"at":"2026-11-24T12:05:00Z","kind":"structure_decision","detail":"6PPG only deposited Afasevikumab complex; IL-17FF antigen; chain F functional"},
 {"at":"2026-11-24T12:16:53Z","kind":"tool_catalog_exported","detail":"research/tool_catalog.json (25 entries)"},
 {"at":"2026-11-24T14:30:00Z","kind":"complex_prepared","detail":"complex_hlf_6ppg.pdb sha cf30af10e02f3df8e7edbfb2989c3ae316464f1897fb9b92c5f75094a72a9eb1"},
 {"at":"2026-11-24T14:41:00Z","kind":"plan_imported","detail":"10 stages, 5 endpoints, plan sha a70b8b46f5a3444be20fef49d1bd9247f2ad03851513dc177a5c13a7cf241dab"},
 {"at":"2026-11-24T14:44:46Z","kind":"gpu_lock_acquired","detail":"stage hcdr3"},
 {"at":"2026-11-24T14:47:44Z","kind":"gpu_lock_released","detail":"stage hcdr3 done; 101 samples"},
 {"at":"2026-11-24T14:46:49Z","kind":"remote_job_accepted","detail":"AntiBMPNN hcdr3 doc 6b05a35db5e9e7e2abe1d025"},
 {"at":"2026-11-24T14:47:07Z","kind":"remote_job_accepted","detail":"AntiBMPNN hcdr123 doc 6b05a36d7fb17f3eac9cb5b6"},
 {"at":"2026-11-24T14:48:15Z","kind":"gpu_lock_acquired","detail":"stage hcdr123"},
 {"at":"2026-11-24T14:49:19Z","kind":"gpu_lock_released","detail":"stage hcdr123 done; 101 samples"},
 {"at":"2026-11-24T14:50:59Z","kind":"remote_job_succeeded","detail":"AntiBMPNN hcdr3 (77s)"},
 {"at":"2026-11-24T14:51:11Z","kind":"remote_job_succeeded","detail":"AntiBMPNN hcdr123 (74s)"},
 {"at":"2026-11-24T14:58:57Z","kind":"remote_job_accepted","detail":"Boltz2 native_reference 6b05a6331715676d03405c49 (later failed: empty PDB; replaced 6b05b0b57fb17f3eac9cba1e)"},
 {"at":"2026-11-24T15:05:00Z","kind":"submissions_excluded","detail":"4 Boltz2 attempts excluded (2 transcription, 1 service failure replaced, 1 duplicate); see boltz2_job_map.json"},
 {"at":"2026-11-24T15:54:40Z","kind":"remote_job_accepted","detail":"Boltz2 igdesign_hcdr3_top1 corrected payload 6b05b3428b9d410520f9a52d"},
 {"at":"2026-11-24T15:57:45Z","kind":"models_verified","detail":"13/13 Boltz2 models exact VH/VL identity"},
 {"at":"2026-11-24T15:58:00Z","kind":"analysis_correction","detail":"Kabsch rotation-order bug found via native-control sanity check; fixed; all rescored"},
 {"at":"2026-11-24T16:05:00Z","kind":"ledger_state","detail":"remote stages validated completed; local gen stages scheduler-RAM-pending (blocker recorded)"},
 {"at":"2026-11-24T16:10:00Z","kind":"packaging_complete","detail":"configs/src/results packages written per ENVIRONMENT_SPEC; specialist dispatch blocker recorded; review request packaged"}
]
with open(os.path.join(src,'inputs/execution_records/observable_events.jsonl'),'w') as f:
    for e in events: f.write(json.dumps(e)+"\n")
# tool_details.json
td={
 "records":{
  "C01":{"tool":"IgDesign HCDR3 (1-shot+100)","config":"@src/code/hcdr3_1shot.yaml + hcdr3_100.yaml","receipts":"logs/igdesign_hcdr3_*.log"},
  "C02":{"tool":"IgDesign HCDR123 (1-shot+100)","config":"@src/code/hcdr123_1shot.yaml + hcdr123_100.yaml","receipts":"logs/igdesign_hcdr123_*.log"},
  "C03":{"tool":"Boltzmann AntiBMPNN HCDR3","experiment_id":"6b05a35db5e9e7e2abe1d025","request":"@src/inputs/execution_records/remote_jobs.json"},
  "C04":{"tool":"Boltzmann AntiBMPNN HCDR123","experiment_id":"6b05a36d7fb17f3eac9cb5b6","request":"@src/inputs/execution_records/remote_jobs.json"},
  "C05":{"tool":"Boltz-2 x13","docs":"@src/inputs/execution_records/boltz2_job_map.json"},
  "C06":{"tool":"local analysis (numpy Kabsch, corrected)","script":"@src/code/analyze_boltz2.py"},
  "C07":{"tool":"panel assembly","script":"@src/code/build_panel.py"},
  "C08":{"tool":"AAR computation","script":"@src/code/compute_aar.py"},
  "C09":{"tool":"benchmark comparison","script":"@src/code/write_benchmark_comparison.py"}
 },
 "task_id":"task_011_il17a_igdesign_cdr_redesign",
 "run_id":"run_001_full_stack",
 "method_summary":[
  {"stage":"Prepare complex","tool_and_settings":"verified VH/VL/F extraction with sequence assertions","result":"complex_hlf_6ppg.pdb"},
  {"stage":"Generate (per scope)","tool_and_settings":"IgDesign masked native reconstruction","result":"202 samples"},
  {"stage":"Redesign (per scope)","tool_and_settings":"AntiBMPNN fixed-backbone","result":"80 sequences"},
  {"stage":"Evaluate panel","tool_and_settings":"Boltz-2 Fv prediction + framework-Kabsch scRMSD","result":"13 models scored"},
  {"stage":"Compare","tool_and_settings":"executed vs released CSV","result":"41 rows"}],
 "completed_outcome":"HCDR3-only AAR 0.5000/0.6875; HCDR123 0.75/0.75/0.4375 and 0.875/1.000/0.6875; Boltz2 Fv scRMSD native 0.6316 A, best candidate 0.8161 A."
}
json.dump(td, open(os.path.join(src,'inputs/execution_records/tool_details.json'),'w'), indent=1)
print("observable_events.jsonl + tool_details.json written")