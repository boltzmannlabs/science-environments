import json, glob, hashlib, os
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
print("=== leaf receipts: recorded artifact paths/hashes ===")
for rid in ['sa-0-bff66b12','sa-1-43fd03ec','sa-2-2030ffbb','sa-0-de78b615','sa-0-dea59e68']:
    f=f'/home/boltzmann10/.sci/subagent-runs/{rid}.json'
    d=json.load(open(f))
    print('\n---',rid,'---')
    print('keys:', list(d.keys()))
    # find recorded effects / artifacts
    for k in ('recorded_effects','artifacts','result','output'):
        if k in d:
            v=d[k]
            s=json.dumps(v)
            print(f' {k}:', s[:1200])
