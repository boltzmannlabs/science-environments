import json
p='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/observable_events.jsonl'
ev=[{'utc':'2026-11-16T19:31:09Z','event':'local reader cap','tool':'epitope_abgen','doc_id':'6afb04eb9850a93adf684c8f','note':'reader1 (PID 1439398, 6h HARD_CAP) exited; last poll 19:29:09Z HTTP 404 = outcome_unknown. LOCAL WATCHDOG ONLY, not a remote failure. Evidence archived under inputs/execution_records/polling/reader1_20261116T1329-1931/.'},
    {'utc':'2026-11-16T19:37:04Z','event':'reader renewal (polling only)','tool':'epitope_abgen','doc_id':'6afb04eb9850a93adf684c8f','note':'reader2 started: PID 2322585, same script/contract (GET /api/result), 120s interval, 6h cap, renewal point ~2026-11-17T01:37Z. No remote inference submitted/restarted. First poll 19:37:08Z: HTTP 404 = outcome_unknown.'}]
with open(p,'a') as f:
    for e in ev: f.write(json.dumps(e)+'\n')
print('events appended')
