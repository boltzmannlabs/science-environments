import re
p='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/polling/README.md'
t=open(p).read()
t=t.replace('120 s interval, 12 h local cap, explicit renewal point',
            '120 s interval, 6 h local cap (script HARD_CAP_S), explicit renewal point')
t=t.replace('- reader2_*/: replacement reader (same doc, same canonical GET /api/result contract,\n  120 s interval, 6 h local cap (script HARD_CAP_S), explicit renewal point).',
            '- reader2 (started 2026-11-16T19:37:04Z, PID 2322585, tracked session proc_86f52c7a8e71):\n  replacement reader, same doc, same canonical GET /api/result contract, 120 s interval,\n  6 h local cap (script HARD_CAP_S) -> expected renewal point ~2026-11-17T01:37Z.\n  First successful poll cycle 19:37:08Z (HTTP 404 = NoOutputFound = outcome_unknown).\n  Live poller.log/poller_state.json continue in scratch t008_poll (append mode; reader2\n  lines begin at its "19:37:07 poller start" marker).')
open(p,'w').write(t)
print('README fixed')
