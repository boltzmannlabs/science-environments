import json, datetime
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
issue={
 'issue_id':'epitope_abgen_6b053046e20bc548f6f4fe16_unknown_state',
 'recorded_utc':'2026-11-24T07:14:00Z',
 'job':{'job_name':'epitope_abgen','doc_id':'6b053046e20bc548f6f4fe16',
        'experiment_name':'Target-Aware CDR Designer / Epitope Conditioned Antibody Generation - 20261124-063548Z - 73c881',
        'receipt_attempt_id':'caf40160b196497a8a1aa6e93a68ca85'},
 'first_observation':{'utc':'2026-11-24T06:36:30Z','status':'unknown','message':'No Output Found','safe_to_retry':False},
 'status_history':[
   {'utc':'2026-11-24T06:36:30Z','poll':1,'status':'unknown','message':'No Output Found'},
   {'utc':'~2026-11-24T06:38Z','poll':2,'status':'unknown','message':'No Output Found (loop warning: repeated identical failure)'},
   {'utc':'~2026-11-24T06:40M','poll':3,'status':'unknown','message':'No Output Found'},
   {'utc':'~2026-11-24T06:48Z','poll':4,'status':'unknown','message':'No Output Found'},
   {'utc':'~2026-11-24T06:55Z','poll':5,'status':'unknown','message':'No Output Found'},
   {'utc':'~2026-11-24T07:10Z','poll':6,'status':'unknown','message':'No Output Found'}],
 'diagnostic':{'boltzmann_fetch_tool_log':'HTTP 404 without JSON (experiment_id+job_name supplied)'},
 'submission_receipt':{'accepted_utc':'2026-11-24T06:35:48Z','input_antibody_sha256':'597fe83c4920d34094928c16bde3fd692468bfa7b6da2815c10a5ff074ca62ff','input_antigen_sha256':'d532ebca25dd17aee1a999ab1c94911e8cce8fa2b39c3fa679c9d64370f0f511'},
 'contract_notes':['Submission was ACCEPTED (doc_id returned); accepted is not completed.',
  'boltzmann_status contract: on status-check error or stop_polling, report blocker and end attempt; No Output Found is a result-service metadata absence, not proof of running/failed computation.',
  'Never resubmit this accepted ID; safe_to_retry=false.',
  'Prior terminal-failed job 6b044b2f8e07760a3d1b018f (deleted-H3 input) preserved as failed attempt 1.'],
 'next_sanctioned_step':'bounded re-check of the SAME doc_id after a wait interval; if still No Output Found, report provider-side unknown-state blocker precisely.'}
json.dump(issue,open(R+'/runs/s4_abgen/ISSUE_job_unknown_state.json','w'),indent=1)
print('issue recorded')
