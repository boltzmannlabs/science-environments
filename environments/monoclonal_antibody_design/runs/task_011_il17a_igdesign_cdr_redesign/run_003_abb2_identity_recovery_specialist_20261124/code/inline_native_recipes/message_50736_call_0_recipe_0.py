import json, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
os.makedirs(os.path.join(TASK,'research/returns'),exist_ok=True)
blocker={
 "blocker_id":"BLK-specialist-snapshot-001",
 "observed_at":"2026-11-24T16:00Z",
 "summary":"delegate_task cannot resolve antibody-specialist-v2 in this continuation: the running agent process captured an empty _specialist_snapshot at construction (before saved_specialists was persisted to the session record).",
 "evidence":[
   "delegate_task error: 'Specialist antibody-specialist-v2 is not enabled in this conversation' (3 attempts)",
   "/home/boltzmann10/.sci/state.db sessions[20261124_111938_b27932].model_config.saved_specialists now contains antibody-specialist-v2 (patched via SessionDB._write_model_config_patch; roundtrip OK)",
   "agent/specialist_runtime.py capture(): snapshot restored from saved_specialists only at agent construction"
 ],
 "impact":"No research-hierarchy dispatch possible from THIS process; execution proceeded MAIN-owned (permitted) and is complete; final independent review cannot be dispatched from this process.",
 "unrecoverable_in_this_process": True,
 "recovery":"Any NEW conversation/resume (fresh agent construction) will restore the snapshot from the session record and can dispatch antibody-specialist-v2 for the final result review.",
 "assigned_review_scope":"See research/review_request_task011.json for the ready-to-dispatch review assignment."
}
json.dump(blocker, open(os.path.join(TASK,'research/returns/blocker_specialist_snapshot.json'),'w'), indent=1)
review_req={
 "phase":"result_review",
 "specialist":"antibody-specialist-v2",
 "delivery":"intermediate",
 "goal":"Delegate final result review to monoclonal-research-coordinator then monoclonal-evidence-reviewer-v2 for task_011.",
 "task_dir":TASK,
 "manifest":{
   "results_dir":"results/",
   "files":["report.md","candidates.csv","shortlist.csv","sequences.fasta","metrics.csv","metrics.json","benchmark_comparison.csv"],
   "structures":"results/structures/ (13 PDBs)",
   "raw":"results/raw/ (generation CSVs, AAR JSONs, panel, job maps, metrics)",
   "ledger":".execution/ledger.sqlite3 (plan sha a70b8b46...)",
   "report_sha256_hint":"recompute at dispatch"
 },
 "review_scope":[
   "verify candidates.csv/shortlist.csv/metrics.csv row scope and numeric values against results/raw/boltz2_metrics.json",
   "verify sequences.fasta records match panel members exactly",
   "verify structures/ models match submitted VH/VL (13/13 previously verified)",
   "audit benchmark_comparison.csv scopes/directions and released-value transcription vs inputs/Afasevikumab-IL17A.csv",
   "check the Kabsch-correction incident documentation (report.md) and excluded-job evidence (results/raw/boltz2_job_map.json)",
   "confirm edit-mask compliance and native-VL preservation across all candidates"
 ]
}
json.dump(review_req, open(os.path.join(TASK,'research/review_request_task011.json'),'w'), indent=1)
print("blocker + review request written")