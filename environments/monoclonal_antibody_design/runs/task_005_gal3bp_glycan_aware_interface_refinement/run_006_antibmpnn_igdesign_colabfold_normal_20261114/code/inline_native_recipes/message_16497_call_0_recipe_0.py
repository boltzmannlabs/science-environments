import json
c=json.load(open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'))
t=c['tools']['igdesign']
print(json.dumps({k:t[k] for k in ('display_name','job_name','description','execution_blocked')},indent=1))
print("REQUEST SCHEMA:")
print(json.dumps(t.get('request_schema') or t.get('schema') or {},indent=1)[:3000])
