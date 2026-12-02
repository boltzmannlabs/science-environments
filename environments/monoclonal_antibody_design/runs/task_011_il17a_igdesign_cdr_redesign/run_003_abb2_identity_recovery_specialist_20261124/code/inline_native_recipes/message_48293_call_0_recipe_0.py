import json
d=json.load(open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'))
t=d['tools']['Boltz2']
print(json.dumps({k:t[k] for k in ('display_name','job_name','status','request_schema','submission')}, indent=1)[:2500])
